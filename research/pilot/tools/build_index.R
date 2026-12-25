#!/usr/bin/env Rscript
# Build the reader views of the IKHIS pilot from its tables.
#
#   Rscript research/pilot/tools/build_index.R [PILOT_DIR]
#
# Reads   entries/*.md                 front matter (family, family_secondary, link_summary, ...) and the link table under INTEGRATION
#         data/observations.csv        one row per observation record (validate_pilot.py --write)
#         data/terms.csv               the vocabulary: term_id, type, label, definition, parent, keep_apart_from, source_wording, raised_in
#         data/observation_tags.csv    obs_id, design_type, term_ids (semicolon separated)
#         data/term_sources.csv        source phrases and the terms they map to
#         data/source_updates.csv, data/supplement/P06.observations.csv (post-review follow-up)
# Writes  INDEX.md       lookups from a term, a design or a study family to entries and observations
#         DICTIONARY.md  the vocabulary with generated "used in" lists
#
# Both outputs are generated. Edit the tables, not the outputs.

suppressPackageStartupMessages(library(knitr))

args <- commandArgs(trailingOnly = TRUE)
pilot <- if (length(args) >= 1) args[1] else "research/pilot"
rd <- function(name) read.csv(file.path(pilot, "data", name), stringsAsFactors = FALSE, check.names = FALSE,
                              na.strings = character(), colClasses = "character", encoding = "UTF-8")
obs <- rd("observations.csv")
terms <- rd("terms.csv")
tags <- rd("observation_tags.csv")
phrases <- rd("term_sources.csv")
updates <- rd("source_updates.csv")
extra <- rd("supplement/P06.observations.csv")
supplement <- "entries/supplement/P06-early-inflammatory-coordination.md"
if (anyDuplicated(updates$obs_id) || !all(updates$obs_id %in% obs$obs_id))
  stop("Duplicate or unknown source update")
if (anyDuplicated(extra$obs_id) || any(extra$obs_id %in% obs$obs_id))
  stop("Supplement overlaps the original records")

FAMILIES <- c(F01 = "Renewal", F02 = "Interfaces", F03 = "Sensing", F04 = "Coordination", F05 = "Presentation",
              F06 = "Selection", F07 = "Extracellular clearance", F08 = "Cellular control", F09 = "Antibody function",
              F10 = "Memory", F11 = "Regulation", F12 = "Recovery")
DESIGNS <- c(
  "HOST: controlled human infection", "HOST: non-infectious human challenge", "HOST: vaccine response in vivo",
  "HOST: ex vivo or in vitro assay of human samples", "HOST: drug effect measured in treated people",
  "HOST: laboratory measurement without an imposed perturbation",
  "PATHOGEN: infections under immune-modifying therapy", "PATHOGEN: infections in an inborn error of immunity",
  "PATHOGEN: infections in an acquired immune deficiency or disease state", "CONTEXT")
TYPES <- c("function", "immune state", "perturbation", "host measurement", "clinical event", "organism or syndrome",
           "design or analysis term")

`%||%` <- function(a, b) if (is.null(a) || length(a) == 0 || all(is.na(a))) b else a
out <- character()
emit <- function(...) out <<- c(out, ...)
table_md <- function(df) emit(kable(df, format = "pipe", row.names = FALSE), "")
join <- function(x) paste(sort(unique(x)), collapse = ", ")
# observation ids in reading order: P04-H2 before P04-H10; within an entry HOST, PATHOGEN, CONTEXT
nat <- function(ids) {
  ids <- unique(ids)
  if (!length(ids)) return(ids)
  pre <- sub("-.*$", "", ids)
  let <- sub("^[^-]*-([A-Z]+)[0-9]*$", "\\1", ids)
  num <- suppressWarnings(as.integer(sub("^.*[A-Z]", "", ids)))
  ids[order(pre, match(let, c("H", "P", "C", "O")), num)]
}

# ---- entries: front matter and link tables --------------------------------
front <- function(path) {
  lines <- readLines(path, encoding = "UTF-8", warn = FALSE)
  ends <- which(lines == "---")
  fm <- lines[(ends[1] + 1):(ends[2] - 1)]
  key <- sub(":.*$", "", fm)
  val <- trimws(sub("^[^:]*:", "", fm))
  out <- as.list(setNames(val, key))
  out$file <- basename(path)
  out$lines <- lines
  out
}
cells <- function(line) trimws(strsplit(sub("^\\|", "", sub("\\|\\s*$", "", line)), "|", fixed = TRUE)[[1]])
link_rows <- function(e) {
  start <- grep("^\\|\\s*Link\\s*\\|", e$lines)
  if (!length(start)) return(NULL)
  i <- start[1] + 2
  rows <- list()
  while (i <= length(e$lines) && grepl("^\\|", e$lines[i])) {
    c <- cells(e$lines[i])
    if (length(c) != 8) stop(sprintf("%s: malformed link table at line %d", e$id, i))
    rows[[length(rows) + 1]] <- data.frame(
      Entry = e$id, Link = c[1], `Host measurement` = c[2], `Clinical event` = c[3], `Study family` = c[4], Kind = c[5],
      Finding = c[6], `Key numbers` = c[7], Certainty = c[8], check.names = FALSE, stringsAsFactors = FALSE)
    i <- i + 1
  }
  if (length(rows)) do.call(rbind, rows) else NULL
}
entry_files <- sort(list.files(file.path(pilot, "entries"), pattern = "^P.*\\.md$", full.names = TRUE))
entries <- lapply(entry_files, front)
names(entries) <- vapply(entries, function(e) e$id, "")
link <- function(e) sprintf("[%s](entries/%s)", e$id, e$file)
family_code <- function(x) regmatches(x, regexpr("F[0-9]{2}", x)) %||% ""
family_label <- function(x) {
  code <- family_code(x)
  rest <- trimws(sub("^F[0-9]{2}", "", x))
  rest <- trimws(sub(FAMILIES[code] %||% "\\b\\B", "", rest, fixed = TRUE))
  trimws(sprintf("%s %s %s", code, FAMILIES[code] %||% "", rest))
}
entry_link <- function(id) {
  # an observation id such as P04-H1 or H2-O3 leads to its entry or check bundle
  key <- sub("-.*$", "", id)
  if (key %in% names(entries)) return(link(entries[[key]]))
  if (grepl("^H", key)) return("[H](checks/host-measurement-checks.md)")
  if (grepl("^C", key)) return("[C](checks/clinical-definition-checks.md)")
  key
}
where_used <- function(ids) {
  if (!length(ids)) return("")
  key <- vapply(ids, entry_link, "")
  paste(vapply(unique(key), function(k) sprintf("%s: %s", k, paste(ids[key == k], collapse = ", ")), ""), collapse = "; ")
}

# ---- tags in long form ----------------------------------------------------
long <- do.call(rbind, lapply(seq_len(nrow(tags)), function(i) {
  ids <- trimws(strsplit(tags$term_ids[i], ";", fixed = TRUE)[[1]])
  ids <- ids[nzchar(ids)]
  if (!length(ids)) return(NULL)
  data.frame(obs_id = tags$obs_id[i], term_id = ids, stringsAsFactors = FALSE)
}))
long <- merge(long, terms[, c("term_id", "type", "label")], by = "term_id", all.x = TRUE)
long <- merge(long, obs[, c("obs_id", "arm", "study_family")], by = "obs_id", all.x = TRUE)

problems <- character()
problems <- c(problems, sprintf("tag for unknown observation: %s", setdiff(tags$obs_id, obs$obs_id)))
problems <- c(problems, sprintf("observation without tags: %s", setdiff(obs$obs_id, tags$obs_id)))
problems <- c(problems, sprintf("unknown term id in tags: %s", unique(long$term_id[is.na(long$label)])))
problems <- c(problems, sprintf("design type not in the list: %s (%s)", tags$obs_id[!tags$design_type %in% DESIGNS],
                                tags$design_type[!tags$design_type %in% DESIGNS]))
problems <- c(problems, sprintf("term type not in the list: %s (%s)", terms$term_id[!terms$type %in% TYPES],
                                terms$type[!terms$type %in% TYPES]))
problems <- c(problems, sprintf("duplicate term id: %s", unique(terms$term_id[duplicated(terms$term_id)])))
problems <- c(problems, sprintf("function term without a family as parent: %s",
                                terms$term_id[terms$type == "function" & !terms$parent %in% names(FAMILIES)]))
problems <- c(problems, sprintf("term never used and not raised anywhere: %s",
                                terms$term_id[!terms$term_id %in% long$term_id & !nzchar(terms$raised_in)]))
words <- vapply(strsplit(terms$definition, "\\s+"), length, 1L)
problems <- c(problems, sprintf("definition longer than 40 words: %s (%d)", terms$term_id[words > 40], words[words > 40]))
problems <- problems[!grepl(": $|: \\(\\)$", problems)]
if (length(problems)) stop(paste(problems, collapse = "\n"))
if (anyDuplicated(tags$obs_id) || anyDuplicated(obs$obs_id) || anyDuplicated(long[c("obs_id", "term_id")]))
  stop("Duplicate observation or repeated term on the same observation")
if (any(!nzchar(trimws(tags$term_ids))) || any(sub(":.*", "", tags$design_type) != obs$arm[match(tags$obs_id, obs$obs_id)]))
  stop("Empty tags or design inconsistent with the observation arm")
if (anyDuplicated(phrases) || !all(phrases$term_id %in% terms$term_id))
  stop("Duplicate mapping or unknown term in term_sources.csv")
parent <- setNames(terms$parent, terms$term_id)
for (id in terms$term_id) {
  seen <- character()
  while (nzchar(id) && !id %in% names(FAMILIES)) {
    if (id %in% seen) stop(sprintf("Term hierarchy cycle at %s", id))
    if (!id %in% names(parent)) stop(sprintf("Unknown parent term %s", id))
    seen <- c(seen, id)
    id <- parent[[id]]
  }
}

# ---- INDEX.md -------------------------------------------------------------
emit("# IKHIS pilot index", "",
     "*Generated by `tools/build_index.R` from the entry files and the tables in `data/`. Do not edit by hand.*", "",
     "Look something up by entry, function family, kind of evidence, immune state, perturbation, host measurement, clinical event, organism, link or study family. An observation id such as `P04-H1` leads to one row of an entry's tables and to one record in `data/`.", "",
     "Counts cover the five reviewed entries and six side checks. See the separate [P06 study list](#supplementary-studies) and [source updates](verification/source-update.md) alongside them. The [dictionary](DICTIONARY.md) also lists phrases with several meanings. Missing terms describe gaps in this index. Records starting with H1–H3 or C1–C3 are format checks. Read their verdicts before using the records.", "")

emit("## 1. Entries", "")
table_md(do.call(rbind, lapply(entries, function(e) data.frame(
  Entry = link(e), Function = e[["function"]],
  Family = paste0(family_label(e$family), if (nzchar(e$family_secondary %||% "")) sprintf(" (with %s)", family_code(e$family_secondary)) else ""),
  Setting = e$setting, `Level (ladder v0.1)` = e$linkage, `Links that carry the bottom line` = e$link_summary %||% "",
  Status = e$status, check.names = FALSE, stringsAsFactors = FALSE))))

emit("## 2. Coverage by function family", "")
fam_of <- vapply(entries, function(e) family_code(e$family), "")
fam2_of <- vapply(entries, function(e) family_code(e$family_secondary %||% ""), "")
fam_terms <- terms[terms$type == "function", ]
table_md(data.frame(
  Family = sprintf("%s %s", names(FAMILIES), FAMILIES),
  Entries = vapply(names(FAMILIES), function(f) paste(c(vapply(entries[fam_of == f], link, ""),
    sprintf("%s (second family)", vapply(entries[fam2_of == f], link, ""))), collapse = ", "), ""),
  `Function terms in the vocabulary` = vapply(names(FAMILIES), function(f) join(fam_terms$label[fam_terms$parent == f]), ""),
  check.names = FALSE, stringsAsFactors = FALSE))

emit("## 3. Coverage by kind of evidence", "",
     "Each observation has one design type. Counts are observation records.", "")
tags$file <- obs$file[match(tags$obs_id, obs$obs_id)]
cols <- intersect(c("P01", "P02", "P03", "P04", "P05", "P06", "H", "C"), unique(tags$file))
cov <- as.data.frame.matrix(table(factor(tags$design_type, levels = DESIGNS), factor(tags$file, levels = cols)))
cov <- cbind(`Design type` = DESIGNS, cov, All = rowSums(cov))
table_md(cov)
emit("The records behind each count:", "")
table_md(data.frame(`Design type` = DESIGNS,
                    Observations = vapply(DESIGNS, function(dt) where_used(nat(tags$obs_id[tags$design_type == dt])), ""),
                    check.names = FALSE, stringsAsFactors = FALSE))

narrower <- function(id) {
  k <- terms$term_id[terms$parent == id]
  unique(c(k, unlist(lapply(k, narrower))))
}
broader <- function(id) {
  p <- terms$parent[terms$term_id == id]
  if (!length(p) || !p %in% terms$term_id) character() else c(p, broader(p))
}
lookup <- function(type, title, intro) {
  d <- long[!is.na(long$type) & long$type == type, ]
  emit(sprintf("## %s", title), "", intro,
       "A term's row also lists the records tagged only with one of its narrower terms; the last column names those terms.", "")
  if (!nrow(d)) { emit("None tagged.", ""); return(invisible()) }
  ids <- unique(c(d$term_id, unlist(lapply(unique(d$term_id), broader))))
  ids <- ids[order(terms$label[match(ids, terms$term_id)])]
  rec <- function(id, arm) where_used(nat(d$obs_id[d$term_id %in% c(id, narrower(id)) & d$arm == arm]))
  table_md(data.frame(
    Term = terms$label[match(ids, terms$term_id)],
    `HOST observations` = vapply(ids, rec, "", arm = "HOST"),
    `PATHOGEN observations` = vapply(ids, rec, "", arm = "PATHOGEN"),
    `Context` = vapply(ids, rec, "", arm = "CONTEXT"),
    `Narrower terms included` = vapply(ids, function(id) join(terms$label[terms$term_id %in% intersect(narrower(id), d$term_id)]), ""),
    check.names = FALSE, stringsAsFactors = FALSE))
}
lookup("immune state", "4. Lookup by immune state", "How immunity was altered: by an inborn error, an acquired condition or a disease state.")
lookup("perturbation", "5. Lookup by perturbation", "What was imposed or given: a drug, a vaccine, a challenge or a stimulus.")
lookup("host measurement", "6. Lookup by host measurement", "What was measured in people or in human samples.")
lookup("clinical event", "7. Lookup by clinical event", "The clinical outcome as the source defines it.")
lookup("organism or syndrome", "8. Lookup by organism or syndrome", "Named only where the source names it.")

emit("## 9. Links between a host measurement and a clinical event", "",
     "Use the [interactive figure](figures/links.html) to filter by which arms are cited. Each row below gives the link number in its entry. The [downloadable table](data/links.csv) includes the specific records cited.", "",
     "- **Kind** (`METHOD.md` section 10). `L1` separate populations. `L2` one study family, group level. `L3` same people, measurement before the event, full risk set. `L4m` formal mediation or correlate-of-protection model. `L4r` an intervention that restores or removes the function itself, compared with no such intervention.",
     "- **Finding.** `supports`, `against`, `inconclusive` (tested, but too imprecise or too biased to say), `not reported` (data collected, analysis unpublished) or `not tested`.",
     "- **Certainty.** `high`, `moderate` or `low`, from four signalling questions and the precision of the estimate.",
     "- The level in section 1 is the older single level per entry (`METHOD.md` section 4, L0 to L4). It names the highest kind of evidence that exists in the entry, whatever that evidence found. `+D` marks comparable results that disagree.", "")
links <- do.call(rbind, lapply(entries, link_rows))
if (!is.null(links)) {
  links$Entry <- vapply(links$Entry, function(i) link(entries[[i]]), "")
  table_md(links[, c("Entry", "Link", "Host measurement", "Clinical event", "Study family", "Kind", "Finding", "Certainty")])
  kf <- as.data.frame.matrix(table(sub("\\s.*$", "", links$Kind), trimws(links$Finding)))
  emit("Rows by kind and finding:", "")
  table_md(cbind(Kind = rownames(kf), kf))
} else emit("No link tables found.", "")

emit("## 10. Study families", "",
     "One row per `study_family` string in the observation records. A row is not always an independent population: some rows are pooled analyses, product labels or definition documents, and some populations overlap. The Study families table of each entry says which rows count once together.", "")
fams <- sort(unique(obs$study_family))
table_md(data.frame(
  `Study family` = fams,
  `Registry or trial id` = vapply(fams, function(f) {
    ids <- trimws(unlist(strsplit(obs$registry_id[obs$study_family == f], "[;,]")))
    join(ids[nzchar(ids)])
  }, ""),
  HOST = vapply(fams, function(f) sum(obs$study_family == f & obs$arm == "HOST"), 1L),
  PATHOGEN = vapply(fams, function(f) sum(obs$study_family == f & obs$arm == "PATHOGEN"), 1L),
  `Both arms` = vapply(fams, function(f) if (all(c("HOST", "PATHOGEN") %in% obs$arm[obs$study_family == f])) "yes" else "", ""),
  Observations = vapply(fams, function(f) where_used(nat(obs$obs_id[obs$study_family == f])), ""),
  check.names = FALSE, stringsAsFactors = FALSE))

emit("## 11. Records flagged in the original review", "",
     "These are the original flags, including partial ones. Consult the [dated source updates](verification/source-update.md) for decisions on these records and the [review list](verification/review-list.md) for questions of interpretation.", "")
verdict <- sub("[ :(].*$", "", obs$verification)
whole <- verdict %in% c("unverifiable", "disputed", "unverified")
part <- !whole & grepl("unverified", paste(obs$comparator, obs$result, obs$uncertainty, obs$limits), ignore.case = TRUE)
need <- obs[whole | part, ]
if (nrow(need)) {
  need$verification[need$obs_id %in% obs$obs_id[part]] <- paste0(need$verification[need$obs_id %in% obs$obs_id[part]], "; part of the record is marked unverified")
  later <- updates[match(need$obs_id, updates$obs_id), ]
  if (anyNA(later$obs_id)) stop("A flagged record has no source follow-up")
  table_md(data.frame(Observation = need$obs_id, Entry = vapply(need$obs_id, entry_link, ""),
                      `Original status` = need$verification, `Follow-up` = later$followup,
                      Source = sub("^(.{0,110}).*$", "\\1", need$citation), Locator = sub("^(.{0,140}).*$", "\\1", need$locator),
                      check.names = FALSE, stringsAsFactors = FALSE))
} else emit("None.", "")

emit("## Supplementary studies", "",
     sprintf("[P06 · Early inflammatory response](%s) concerns F04 coordination. These %d observations are listed separately pending independent review. They do not enter the preceding tables. See the [record file](data/supplement/P06.observations.csv) for contrasts and limitations.", supplement, nrow(extra)), "")
families <- unique(extra$study_family)
table_md(do.call(rbind, lapply(families, function(f) {
  d <- extra[extra$study_family == f, ]
  if (nrow(unique(d[, c("arm", "setting", "citation", "url")])) != 1L)
    stop(sprintf("Inconsistent supplementary reference for %s", f))
  anchor <- if (d$arm[1] == "HOST") "start-with-the-experimental-observation" else "start-with-a-clinical-event"
  data.frame(Arm = d$arm[1], Question = sprintf("[%s](%s#%s)", d$setting[1], supplement, anchor),
             Records = paste(d$obs_id, collapse = ", "), Source = sprintf("[%s](%s)", d$citation[1], d$url[1]))
})))
writeLines(out, file.path(pilot, "INDEX.md"))
cat(sprintf("wrote INDEX.md (%d lines)\n", length(out)))

# ---- DICTIONARY.md --------------------------------------------------------
out <- character()
emit("# IKHIS pilot dictionary", "",
     "*Generated by `tools/build_index.R` from the vocabulary, tag and source phrase tables.*", "",
     "Use the [index](INDEX.md) for the five reviewed entries and side checks. [P06](entries/supplement/P06-early-inflammatory-coordination.md) has its own terms pending review. Each definition has at most 40 words. The last column points to observation records.", "",
     "## Phrases with several meanings", "",
     "Each row comes from one entry or check. Select the definition that fits the source and its outcome. A phrase can also group several distinct concepts.", "")
key <- paste(phrases$source, phrases$raised_term, sep = "\t")
multi <- unique(key[duplicated(key)])
multi <- multi[order(tolower(phrases$raised_term[match(multi, key)]))]
table_md(data.frame(
  Phrase = phrases$raised_term[match(multi, key)],
  Source = vapply(phrases$source[match(multi, key)], entry_link, ""),
  `Dictionary terms` = vapply(multi, function(k) {
    ids <- phrases$term_id[key == k]
    paste(sprintf("%s (`%s`)", terms$label[match(ids, terms$term_id)], ids), collapse = " · ")
  }, ""), check.names = FALSE))
used <- function(id) where_used(nat(long$obs_id[long$term_id == id]))
for (type in TYPES) {
  d <- terms[terms$type == type, ]
  if (!nrow(d)) next
  d <- d[order(tolower(d$label)), ]
  emit(sprintf("## %s%s", toupper(substr(type, 1, 1)), substring(type, 2)), "")
  table_md(data.frame(
    Term = sprintf("**%s** `%s`%s", d$label, d$term_id,
                   ifelse(d$parent %in% terms$term_id, sprintf(". Narrower than: %s", terms$label[match(d$parent, terms$term_id)]), "")),
    Definition = d$definition, `Keep apart from` = d$keep_apart_from,
    `Wording in the sources` = d$source_wording,
    `Used in` = vapply(d$term_id, function(id) {
      u <- used(id)
      raised <- d$raised_in[d$term_id == id]
      if (nzchar(u)) u else if (type == "function") sprintf("entries: %s", raised) else sprintf("raised in %s; no observation tagged", raised)
    }, ""),
    check.names = FALSE, stringsAsFactors = FALSE))
}
# Reuse the provisional glossary directly to avoid a second set of definitions.
page <- readLines(file.path(pilot, supplement), warn = FALSE, encoding = "UTF-8")
header <- which(page == "| Term | Meaning here | Keep separate |")
if (length(header) != 1L) stop("Missing supplementary glossary")
glossary <- page[header:length(page)]
end <- which(!startsWith(glossary, "|"))[1] - 1L
if (is.na(end) || end < 3) stop("Empty supplementary glossary")
emit("## Supplementary glossary", "",
     sprintf("The [P06 assessment](%s#dictionary-and-review-record) uses these provisional definitions. They are outside the reviewed vocabulary counts.", supplement), "",
     glossary[seq_len(end)], "")
writeLines(out, file.path(pilot, "DICTIONARY.md"))
cat(sprintf("wrote DICTIONARY.md (%d lines)\n", length(out)))
