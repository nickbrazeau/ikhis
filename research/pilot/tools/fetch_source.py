#!/usr/bin/env python3
"""Fetch and snapshot a public source for the IKHIS pilot.

Only sanctioned machine routes are used: NCBI E-utilities, the Europe PMC REST
API, the ClinicalTrials.gov v2 API and direct file URLs. Publisher and PMC web
pages that refuse automated access are never scraped; such sources are recorded
as "abstract only" so a person can supply the full text.

Usage:
    python -I fetch_source.py --cache DIR ID [ID ...]

ID forms:
    PMC1234567            PubMed Central full text (JATS XML -> text with tables)
    12345678 | PMID:123   PubMed record (abstract); follows to PMC when available
    NCT01234567           ClinicalTrials.gov record, including posted results
    https://...           direct file (PDF text is extracted when pypdf is present)

Each source gets its own directory under DIR holding the raw download and a
plain-text rendering. DIR/manifest.json records URL, retrieval time, SHA-256
and whether a machine-readable body was obtained. Snapshots are a local cache:
do not commit publisher text to the repository.
"""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import hashlib
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = "research-snapshot-tool/0.1"  # never name the project in a request
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
CTGOV = "https://clinicaltrials.gov/api/v2/studies"
IDCONV = "https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/"


def http_get(url: str, timeout: int = 90, retries: int = 3) -> tuple[int, bytes]:
    last = (0, b"")
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as err:
            last = (err.code, err.read() or b"")
            if err.code not in (429, 500, 502, 503, 504):
                return last
        except Exception as err:  # network errors are reported, not raised
            last = (0, str(err).encode())
        time.sleep(1.5 * (attempt + 1))
    return last


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


# ---------------------------------------------------------------- JATS -> text

BLOCKS = {"table-wrap", "fig", "supplementary-material", "boxed-text", "disp-quote", "list"}


def inline_text(node: ET.Element) -> str:
    """Text of a node, with sub/superscripts made explicit and xrefs kept."""
    parts: list[str] = []

    def walk(el: ET.Element) -> None:
        name = local(el.tag)
        if name in ("table-wrap", "fig", "supplementary-material"):
            return
        if name == "sup":
            parts.append("^")
        if name == "sub":
            parts.append("_")
        if el.text:
            parts.append(el.text)
        for child in el:
            walk(child)
            if child.tail:
                parts.append(child.tail)

    walk(node)
    return squash("".join(parts))


def render_table(tw: ET.Element) -> list[str]:
    out: list[str] = []
    label = squash("".join(tw.find("label").itertext())) if tw.find("label") is not None else "Table"
    cap = tw.find("caption")
    out.append(f"\n[TABLE] {label}. {inline_text(cap) if cap is not None else ''}".rstrip())
    rows = [el for el in tw.iter() if local(el.tag) == "tr"]
    if not rows:
        hrefs = [v for el in tw.iter() for k, v in el.attrib.items() if k.endswith("href")]
        out.append(f"  [table body is an image or missing; not machine-readable {hrefs}]")
    for tr in rows:
        cells = []
        for cell in tr:
            if local(cell.tag) in ("td", "th"):
                span = cell.attrib.get("colspan")
                text = inline_text(cell)
                cells.append(f"{text} <colspan={span}>" if span and span != "1" else text)
        out.append("  | " + " | ".join(cells) + " |")
    for foot in tw.iter():
        if local(foot.tag) == "table-wrap-foot":
            out.append("  [table footnotes] " + inline_text(foot))
    out.append("[/TABLE]\n")
    return out


def render_block(el: ET.Element, depth: int, out: list[str]) -> None:
    name = local(el.tag)
    if name == "sec":
        title = el.find("title")
        if title is not None:
            out.append(f"\n{'#' * min(depth + 2, 6)} {inline_text(title)}\n")
        for child in el:
            if local(child.tag) != "title":
                render_block(child, depth + 1, out)
    elif name == "p":
        text = inline_text(el)
        if text:
            out.append(text + "\n")
        for sub in el.iter():
            if sub is not el and local(sub.tag) in ("table-wrap", "fig", "supplementary-material"):
                render_block(sub, depth, out)
    elif name == "table-wrap":
        out.extend(render_table(el))
    elif name == "fig":
        label = el.find("label")
        cap = el.find("caption")
        out.append(
            f"\n[FIGURE] {inline_text(label) if label is not None else 'Figure'}. "
            f"{inline_text(cap) if cap is not None else ''} [image not machine-readable]\n"
        )
    elif name == "supplementary-material":
        hrefs = [v for sub in el.iter() for k, v in sub.attrib.items() if k.endswith("href")]
        out.append(f"\n[SUPPLEMENT] {inline_text(el)} {hrefs}\n")
    elif name == "list":
        for item in el:
            if local(item.tag) == "list-item":
                out.append("- " + inline_text(item))
        out.append("")
    elif name in ("boxed-text", "disp-quote", "statement", "fn-group", "notes", "ack", "glossary", "app-group", "app"):
        title = el.find("title")
        if title is not None:
            out.append(f"\n### {inline_text(title)}\n")
        for child in el:
            if local(child.tag) != "title":
                render_block(child, depth + 1, out)
    elif name in ("title", "label"):
        return
    else:
        text = inline_text(el)
        if text:
            out.append(text + "\n")


def jats_to_text(xml_bytes: bytes) -> tuple[str, dict]:
    root = ET.fromstring(xml_bytes)
    # An E-utilities error can itself be well-formed XML. Never treat that
    # envelope as a paper with the body withheld.
    article = next((el for el in root.iter() if local(el.tag) == "article"), None)
    if article is None:
        raise ET.ParseError("no article in response")
    for el in article.iter():  # strip namespaces so find() works
        el.tag = local(el.tag)
    info: dict = {}
    out: list[str] = []
    front = article.find("front")
    if front is not None:
        title = front.find(".//article-title")
        journal = front.find(".//journal-title")
        year = front.find(".//pub-date/year")
        info["title"] = inline_text(title) if title is not None else ""
        info["journal"] = inline_text(journal) if journal is not None else ""
        info["year"] = year.text if year is not None else ""
        for aid in front.iter("article-id"):
            info[aid.attrib.get("pub-id-type", "id")] = (aid.text or "").strip()
        out.append(f"# {info['title']}\n")
        out.append(f"{info['journal']} {info['year']} | ids: " + ", ".join(
            f"{k}={v}" for k, v in info.items() if k in ("pmid", "pmcid", "pmc", "doi", "pmcaid")) + "\n")
        for abstract in front.iter("abstract"):
            out.append("\n## Abstract\n")
            for child in abstract:
                render_block(child, 1, out)
    body = article.find("body")
    info["has_body"] = body is not None and len(list(body)) > 0
    if info["has_body"]:
        out.append("\n## BODY\n")
        for child in body:
            render_block(child, 0, out)
    else:
        out.append("\n[NO MACHINE-READABLE BODY: PMC did not release the article body as XML. "
                   "Only the front matter above is available by this route.]\n")
    floats = article.find("floats-group")
    if floats is not None:
        out.append("\n## FLOATS (tables and figures)\n")
        for child in floats:
            render_block(child, 0, out)
    back = article.find("back")
    if back is not None:
        for child in back:
            if child.tag in ("notes", "fn-group", "app-group", "sec"):
                render_block(child, 0, out)
        refs = list(back.iter("ref"))
        if refs:
            out.append("\n## REFERENCES (compact)\n")
            for ref in refs:
                label = ref.find("label")
                cit = next((c for c in ref if c.tag in ("element-citation", "mixed-citation", "citation")), None)
                if cit is None:
                    continue
                surname = cit.find(".//surname")
                year = cit.find(".//year")
                source = cit.find(".//source")
                atitle = cit.find(".//article-title")
                ids = [f"{p.attrib.get('pub-id-type')}={squash(p.text or '')}" for p in cit.iter("pub-id")]
                out.append(
                    f"[{inline_text(label) if label is not None else '?'}] "
                    f"{surname.text if surname is not None else ''} "
                    f"{year.text if year is not None else ''}. "
                    f"{inline_text(atitle)[:160] if atitle is not None else ''}. "
                    f"{inline_text(source) if source is not None else ''} {' '.join(ids)}"
                )
    info["n_tables"] = sum(1 for _ in article.iter("table-wrap"))
    return "\n".join(out), info


# ---------------------------------------------------------------- fetchers

def fetch_pmc(pmcid: str, dest: pathlib.Path) -> dict:
    num = pmcid.upper().replace("PMC", "")
    rec = {"id": f"PMC{num}", "kind": "pmc"}
    url = f"{EUTILS}/efetch.fcgi?db=pmc&id={num}&rettype=xml&tool=research-snapshot-tool"
    status, raw = http_get(url)
    time.sleep(0.4)
    text, info = "", {}
    if status == 200 and raw:
        try:
            text, info = jats_to_text(raw)
        except ET.ParseError as err:
            rec["note"] = f"efetch XML parse error: {err}"
    if not info.get("has_body"):
        url2 = f"{EPMC}/PMC{num}/fullTextXML"
        status2, raw2 = http_get(url2)
        if status2 == 200 and raw2:
            try:
                text2, info2 = jats_to_text(raw2)
                if info2.get("has_body") or not info:
                    url, raw, text, info = url2, raw2, text2, info2
                    rec.pop("note", None)
            except ET.ParseError:
                pass
        if not info:
            message = rec.get("note", f"efetch HTTP {status}")
            rec.update({"ok": False, "note": f"{message}. No article returned by Europe PMC (HTTP {status2})."})
            return rec
    (dest / "source.xml").write_bytes(raw)
    (dest / "fulltext.txt").write_text(text, encoding="utf-8")
    rec.update({
        "ok": True, "url": url, "sha256": hashlib.sha256(raw).hexdigest(),
        "text_path": str(dest / "fulltext.txt"), "chars": len(text),
        "has_body": bool(info.get("has_body")), "n_tables": info.get("n_tables", 0),
        "title": info.get("title", ""), "journal": info.get("journal", ""), "year": info.get("year", ""),
        "pmid": info.get("pmid", ""), "doi": info.get("doi", ""),
        "access": "full text (PMC XML)" if info.get("has_body") else "front matter only (PMC withholds body XML)",
    })
    return rec


def pmid_to_pmcid(pmid: str) -> str:
    status, raw = http_get(f"{IDCONV}?ids={pmid}&format=json&tool=research-snapshot-tool")
    time.sleep(0.4)
    if status == 200:
        try:
            for record in json.loads(raw).get("records", []):
                if record.get("pmcid"):
                    return record["pmcid"]
        except json.JSONDecodeError:
            pass
    return ""


def fetch_pubmed(pmid: str, dest: pathlib.Path) -> dict:
    rec = {"id": f"PMID{pmid}", "kind": "pubmed"}
    url = f"{EUTILS}/efetch.fcgi?db=pubmed&id={pmid}&retmode=xml&tool=research-snapshot-tool"
    status, raw = http_get(url)
    time.sleep(0.4)
    if status != 200 or not raw:
        rec.update({"ok": False, "note": f"HTTP {status}"})
        return rec
    root = ET.fromstring(raw)
    art = root.find("./PubmedArticle")
    book = art is None
    if book:
        art = root.find("./PubmedBookArticle")
    if art is None:
        rec.update({"ok": False, "note": "no PubMed article or book record in response"})
        return rec
    document = "BookDocument" if book else "MedlineCitation"
    if art.findtext(f"./{document}/PMID") != pmid:
        rec.update({"ok": False, "note": "returned PMID does not match the requested record"})
        return rec
    get = lambda path: squash("".join(art.find(path).itertext())) if art.find(path) is not None else ""
    # Some primary reports are PubmedBookArticle records. A chapter may
    # have its own title and authors in addition to those of the book.
    if book:
        title = get("./BookDocument/ArticleTitle") or get("./BookDocument/Book/BookTitle")
        journal = get("./BookDocument/Book/CollectionTitle") or get("./BookDocument/Book/Publisher/PublisherName")
        year = get("./BookDocument/Book/PubDate/Year") or get("./BookDocument/Book/PubDate/MedlineDate")
        citation = f"{journal} {year}".strip()
        byline = art.findall("./BookDocument/AuthorList/Author") or art.findall("./BookDocument/Book/AuthorList/Author")
        types = art.findall("./BookDocument/PublicationType")
        id_paths = ("./BookDocument/ArticleIdList/ArticleId", "./PubmedBookData/ArticleIdList/ArticleId")
    else:
        title = get("./MedlineCitation/Article/ArticleTitle")
        journal = get(".//Journal/ISOAbbreviation") or get(".//Journal/Title")
        year = get(".//JournalIssue/PubDate/Year") or get(".//JournalIssue/PubDate/MedlineDate")
        volume, issue, pages = get(".//JournalIssue/Volume"), get(".//JournalIssue/Issue"), get(".//Pagination/MedlinePgn")
        citation = f"{journal} {year};{volume}({issue}):{pages}"
        byline = art.findall(".//AuthorList/Author")
        types = art.findall(".//PublicationTypeList/PublicationType")
        id_paths = ("./PubmedData/ArticleIdList/ArticleId",)
    authors = [squash(f"{a.findtext('LastName') or ''} {a.findtext('Initials') or ''}") for a in byline]
    collective = [squash(a.findtext("CollectiveName") or "") for a in byline if a.findtext("CollectiveName")]
    # Only the record's own identifiers: reference lists carry ArticleIdLists too.
    ids = {i.attrib.get("IdType"): (i.text or "").strip() for path in id_paths for i in art.findall(path)}
    lines = [f"# {title}\n", f"{citation} | PMID {pmid} | " + ", ".join(f"{k}={v}" for k, v in ids.items())]
    lines.append("Authors: " + ", ".join([a for a in authors if a][:12] + collective) + (" et al." if len(authors) > 12 else ""))
    lines.append("Publication types: " + "; ".join(squash("".join(p.itertext())) for p in types))
    registry = [squash("".join(a.itertext())) for a in art.findall(".//DataBankList/DataBank/AccessionNumberList/AccessionNumber")]
    if registry:
        lines.append("Registry/accession numbers: " + ", ".join(registry))
    notes = [f"{c.attrib.get('RefType')}: {squash(c.findtext('RefSource') or '')} PMID {squash(c.findtext('PMID') or '')}"
             for c in art.findall(".//CommentsCorrectionsList/CommentsCorrections")
             if c.attrib.get("RefType") not in ("Cites",)]
    if notes:
        lines.append("Linked records (errata, comments, republications): " + " | ".join(notes[:20]))
    lines.append("\n## Abstract\n")
    abstract = art.findall("./BookDocument/Abstract/AbstractText" if book else "./MedlineCitation/Article/Abstract/AbstractText")
    if abstract:
        for part in abstract:
            label = part.attrib.get("Label")
            lines.append((f"{label}: " if label else "") + squash("".join(part.itertext())) + "\n")
    else:
        lines.append("[no abstract in PubMed]\n")
    pmcid = ids.get("pmc") or pmid_to_pmcid(pmid)
    if book and not pmcid:
        lines.append("\n[ABSTRACT ONLY by this route. PubMed book record. No PMC identifier returned.]\n")
    else:
        lines.append("\n[ABSTRACT ONLY by this route. Full text is "
                     + (f"in PMC as {pmcid}: fetch that ID." if pmcid else "not in PMC; publisher access is needed.") + "]\n")
    text = "\n".join(lines)
    (dest / "source.xml").write_bytes(raw)
    (dest / "abstract.txt").write_text(text, encoding="utf-8")
    rec.update({
        "ok": True, "url": url, "sha256": hashlib.sha256(raw).hexdigest(),
        "text_path": str(dest / "abstract.txt"), "chars": len(text), "has_body": False,
        "title": title, "journal": journal, "year": year, "pmid": pmid, "doi": ids.get("doi", ""),
        "pmcid": pmcid, "access": "abstract only (PubMed)",
    })
    return rec


def fmt_measure(m: dict) -> str:
    value = m.get("value", "")
    extra = []
    if m.get("spread"):
        extra.append(f"spread {m['spread']}")
    if m.get("lowerLimit") or m.get("upperLimit"):
        extra.append(f"{m.get('lowerLimit', '')} to {m.get('upperLimit', '')}")
    if m.get("comment"):
        extra.append(m["comment"])
    return f"{m.get('groupId')}={value}" + (f" ({'; '.join(extra)})" if extra else "")


def ctgov_to_text(study: dict) -> str:
    ps = study.get("protocolSection", {})
    rs = study.get("resultsSection", {})
    ident = ps.get("identificationModule", {})
    out = [f"# {ident.get('officialTitle') or ident.get('briefTitle')}\n",
           f"NCT: {ident.get('nctId')} | acronym: {ident.get('acronym', '')} | sponsor: "
           f"{ps.get('sponsorCollaboratorsModule', {}).get('leadSponsor', {}).get('name', '')}"]
    status = ps.get("statusModule", {})
    out.append(f"Status: {status.get('overallStatus')} | start {status.get('startDateStruct', {}).get('date')} | "
               f"primary completion {status.get('primaryCompletionDateStruct', {}).get('date')} | "
               f"results first posted {status.get('resultsFirstPostDateStruct', {}).get('date')} | "
               f"last update {status.get('lastUpdatePostDateStruct', {}).get('date')}")
    design = ps.get("designModule", {})
    out.append(f"Design: {design.get('studyType')} | phases {design.get('phases')} | "
               f"{json.dumps(design.get('designInfo', {}))} | enrollment {design.get('enrollmentInfo', {})}")
    out.append("\n## Arms and interventions\n")
    for arm in ps.get("armsInterventionsModule", {}).get("armGroups", []):
        out.append(f"- {arm.get('label')} [{arm.get('type')}]: {squash(arm.get('description', ''))}")
    out.append("\n## Registered outcomes (protocol section)\n")
    om = ps.get("outcomesModule", {})
    for kind in ("primaryOutcomes", "secondaryOutcomes", "otherOutcomes"):
        for item in om.get(kind, []):
            out.append(f"- [{kind}] {item.get('measure')} | time frame: {item.get('timeFrame')} | {squash(item.get('description', ''))}")
    elig = ps.get("eligibilityModule", {})
    out.append("\n## Eligibility\n")
    out.append(squash(elig.get("eligibilityCriteria", ""))[:6000])
    refs = ps.get("referencesModule", {}).get("references", [])
    if refs:
        out.append("\n## Linked publications\n")
        for ref in refs:
            out.append(f"- [{ref.get('type')}] PMID {ref.get('pmid', '')}: {squash(ref.get('citation', ''))[:300]}")
    if not rs:
        out.append("\n[NO POSTED RESULTS in this registry record]\n")
        return "\n".join(out)
    flow = rs.get("participantFlowModule", {})
    out.append("\n## RESULTS: participant flow\n")
    if flow.get("preAssignmentDetails"):
        out.append("Pre-assignment: " + squash(flow["preAssignmentDetails"]))
    for group in flow.get("groups", []):
        out.append(f"- group {group.get('id')}: {group.get('title')} | {squash(group.get('description', ''))[:400]}")
    for period in flow.get("periods", []):
        out.append(f"Period: {period.get('title')}")
        for ms in period.get("milestones", []):
            out.append(f"  {ms.get('type')}: " + ", ".join(f"{a.get('groupId')}={a.get('numSubjects')}" for a in ms.get("achievements", [])))
        for dw in period.get("dropWithdraws", []):
            out.append(f"  withdrawn ({dw.get('type')}): " + ", ".join(f"{r.get('groupId')}={r.get('numSubjects')}" for r in dw.get("reasons", [])))
    out.append("\n## RESULTS: outcome measures\n")
    for measure in rs.get("outcomeMeasuresModule", {}).get("outcomeMeasures", []):
        out.append(f"\n### [{measure.get('type')}] {measure.get('title')}")
        out.append(f"Description: {squash(measure.get('description', ''))}")
        out.append(f"Analysis population: {squash(measure.get('populationDescription', ''))}")
        out.append(f"Time frame: {measure.get('timeFrame')} | param: {measure.get('paramType')} | dispersion: {measure.get('dispersionType')} | unit: {measure.get('unitOfMeasure')}")
        for group in measure.get("groups", []):
            out.append(f"  group {group.get('id')}: {group.get('title')}")
        for denom in measure.get("denoms", []):
            out.append(f"  denominator ({denom.get('units')}): " + ", ".join(f"{c.get('groupId')}={c.get('value')}" for c in denom.get("counts", [])))
        for cls in measure.get("classes", []):
            for cat in cls.get("categories", []):
                label = " / ".join(x for x in (cls.get("title"), cat.get("title")) if x)
                out.append(f"  {label or 'value'}: " + ", ".join(fmt_measure(m) for m in cat.get("measurements", [])))
        for an in measure.get("analyses", []):
            out.append("  analysis: " + json.dumps({k: v for k, v in an.items() if v not in (None, "", [])})[:900])
    ae = rs.get("adverseEventsModule", {})
    out.append("\n## RESULTS: adverse events\n")
    out.append(f"Frequency threshold for 'other' events: {ae.get('frequencyThreshold')}% | time frame: {squash(ae.get('timeFrame', ''))} | {squash(ae.get('description', ''))}")
    for group in ae.get("eventGroups", []):
        out.append(f"  group {group.get('id')}: {group.get('title')} | deaths {group.get('deathsNumAffected')}/{group.get('deathsNumAtRisk')} | "
                   f"serious {group.get('seriousNumAffected')}/{group.get('seriousNumAtRisk')} | other {group.get('otherNumAffected')}/{group.get('otherNumAtRisk')}")
    for kind in ("seriousEvents", "otherEvents"):
        out.append(f"\n### {kind}\n")
        for event in ae.get(kind, []):
            stats = ", ".join(f"{s.get('groupId')}: {s.get('numAffected')}/{s.get('numAtRisk')} affected"
                              + (f" ({s.get('numEvents')} events)" if s.get("numEvents") is not None else "")
                              for s in event.get("stats", []))
            out.append(f"  [{event.get('organSystem')}] {event.get('term')}: {stats}")
    limits = rs.get("moreInfoModule", {}).get("limitationsAndCaveats", {}).get("description")
    if limits:
        out.append("\nLimitations stated by sponsor: " + squash(limits))
    return "\n".join(out)


def fetch_nct(nct: str, dest: pathlib.Path) -> dict:
    rec = {"id": nct.upper(), "kind": "clinicaltrials.gov"}
    url = f"{CTGOV}/{nct.upper()}"
    status, raw = http_get(url)
    if status != 200 or not raw:
        rec.update({"ok": False, "note": f"HTTP {status}"})
        return rec
    study = json.loads(raw)
    text = ctgov_to_text(study)
    (dest / "record.json").write_bytes(raw)
    (dest / "record.txt").write_text(text, encoding="utf-8")
    rec.update({
        "ok": True, "url": url, "sha256": hashlib.sha256(raw).hexdigest(),
        "text_path": str(dest / "record.txt"), "chars": len(text),
        "has_body": bool(study.get("resultsSection")),
        "title": study.get("protocolSection", {}).get("identificationModule", {}).get("briefTitle", ""),
        "access": "registry record with posted results" if study.get("resultsSection") else "registry record, no posted results",
    })
    return rec


def fetch_url(url: str, dest: pathlib.Path) -> dict:
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", urllib.parse.urlparse(url).path.rsplit("/", 1)[-1])[:80] or "download"
    rec = {"id": "URL:" + url, "kind": "url"}
    status, raw = http_get(url, timeout=180)
    if status != 200 or not raw:
        rec.update({"ok": False, "note": f"HTTP {status}"})
        return rec
    path = dest / name
    path.write_bytes(raw)
    text_path, chars, note = "", 0, ""
    if raw[:5] == b"%PDF-":
        try:
            from pypdf import PdfReader  # optional dependency
            reader = PdfReader(str(path))
            pages = [f"\n\n=====PAGE {i}=====\n{page.extract_text() or ''}" for i, page in enumerate(reader.pages, 1)]
            text = "".join(pages)
            (dest / (name + ".txt")).write_text(text, encoding="utf-8")
            text_path, chars = str(dest / (name + ".txt")), len(text)
            if chars < 200 * max(len(reader.pages), 1):
                note = "little or no text layer (scanned?): view the PDF pages directly"
        except ImportError:
            note = "pypdf not installed: read the PDF pages directly"
    elif raw.lstrip()[:1] == b"<":
        # XML or HTML (for example a DailyMed label): keep a tag-stripped text rendering.
        import html as html_lib
        decoded = raw.decode("utf-8", errors="ignore")
        decoded = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", decoded)
        decoded = re.sub(r"(?i)</(p|div|tr|li|h\d|title|paragraph|section|table|item|caption)>", "\n", decoded)
        decoded = re.sub(r"(?i)</(td|th)>", " | ", decoded)
        text = html_lib.unescape(re.sub(r"<[^>]+>", " ", decoded))
        text = "\n".join(squash(line) for line in text.splitlines() if squash(line))
        (dest / (name + ".txt")).write_text(text, encoding="utf-8")
        text_path, chars = str(dest / (name + ".txt")), len(text)
        note = "markup stripped to text; check it is real content and not a bot-check page"
    rec.update({"ok": True, "url": url, "sha256": hashlib.sha256(raw).hexdigest(), "raw_path": str(path),
                "text_path": text_path, "chars": chars, "has_body": bool(chars), "note": note, "access": "direct file"})
    return rec


def safe_dir(cache: pathlib.Path, ident: str) -> pathlib.Path:
    path = cache / re.sub(r"[^A-Za-z0-9._-]+", "_", ident)[:100]
    path.mkdir(parents=True, exist_ok=True)
    return path


def fetch(ident: str, cache: pathlib.Path) -> list[dict]:
    ident = ident.strip()
    records: list[dict] = []
    if re.fullmatch(r"(?i)PMC\d+", ident):
        records.append(fetch_pmc(ident, safe_dir(cache, ident.upper())))
    elif re.fullmatch(r"(?i)(PMID:?\s*)?\d{4,9}", ident):
        pmid = re.sub(r"\D", "", ident)
        rec = fetch_pubmed(pmid, safe_dir(cache, f"PMID{pmid}"))
        records.append(rec)
        if rec.get("pmcid"):
            records.append(fetch_pmc(rec["pmcid"], safe_dir(cache, rec["pmcid"].upper())))
    elif re.fullmatch(r"(?i)NCT\d{8}", ident):
        records.append(fetch_nct(ident, safe_dir(cache, ident.upper())))
    elif ident.lower().startswith(("http://", "https://")):
        digest = hashlib.sha256(ident.encode()).hexdigest()[:12]
        records.append(fetch_url(ident, safe_dir(cache, "URL_" + digest)))
    else:
        records.append({"id": ident, "ok": False, "note": "unrecognised identifier"})
    for rec in records:
        rec["retrieved_utc"] = now_utc()
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cache", required=True, help="cache directory for snapshots")
    parser.add_argument("ids", nargs="+")
    args = parser.parse_args()
    cache = pathlib.Path(args.cache).expanduser().resolve()
    cache.mkdir(parents=True, exist_ok=True)
    manifest_path = cache / "manifest.json"
    fetched: list[dict] = []
    for ident in args.ids:
        for rec in fetch(ident, cache):
            fetched.append(rec)
            state = "OK " if rec.get("ok") else "FAIL"
            print(f"{state} {rec['id']:<16} {rec.get('access', rec.get('note', '')):<46} "
                  f"chars={rec.get('chars', 0):<7} tables={rec.get('n_tables', '-')} -> {rec.get('text_path', '')}")
            if rec.get("note"):
                print(f"     note: {rec['note']}")
    # Several readers may fetch at once: update the shared manifest under a lock.
    with open(cache / ".manifest.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
        for rec in fetched:
            manifest[rec["id"]] = rec
        tmp = manifest_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(manifest, indent=1, sort_keys=True), encoding="utf-8")
        tmp.replace(manifest_path)
        fcntl.flock(lock, fcntl.LOCK_UN)
    return 0


if __name__ == "__main__":
    sys.exit(main())
