"""Offline regression tests. Pair judgments below are synthetic."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("triangulation", Path(__file__).with_name("check.py"))
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def pair(fit="same", data="independent", methods="distinct", bias="distinct", pattern="for"):
    return dict(fit=fit, data=data, methods=methods, bias=bias, pattern=pattern)


class DecisionTests(unittest.TestCase):
    def test_different_outcome_or_unverified_mapping(self):
        for fit, verdict in [("different", "Different questions"), ("unknown", "Unresolved")]:
            self.assertEqual(check.decision(pair(fit, "na", "na", "na", "na")), verdict)

    def test_shared_or_unverified_participants(self):
        for data, verdict in [("shared", "Dependent"), ("unknown", "Unresolved")]:
            self.assertEqual(check.decision(pair("same", data, "na", "na", "na")), verdict)

    def test_repeat_design_is_replication(self):
        self.assertEqual(check.decision(pair(methods="same", bias="na", pattern="na")),
                         "Replication only")

    def test_different_designs_can_share_measurement_error(self):
        for bias, verdict in [("shared", "Shared bias"), ("unknown", "Unresolved")]:
            self.assertEqual(check.decision(pair(bias=bias, pattern="na")), verdict)

    def test_convergence_does_not_require_a_measured_mediator(self):
        self.assertEqual(check.decision(pair()), "Convergent for")
        self.assertEqual(check.decision(pair(pattern="against")), "Convergent against")

    def test_negligible_requires_prior_bounds(self):
        with self.assertRaisesRegex(ValueError, "prior bounds"):
            check.decision(pair(pattern="negligible"))
        self.assertEqual(check.decision(pair(pattern="negligible"), prior_bounds=True),
                         "Convergent on a negligible effect")

    def test_uncertainty_is_distinct_from_conflict(self):
        self.assertEqual(check.decision(pair(pattern="inconclusive")), "Inconclusive")
        self.assertEqual(check.decision(pair(pattern="discordant")), "Discordant")

    def test_against_and_discordant_pairs_remain_visible(self):
        result = check.pair_summary([pair(), pair(), pair(pattern="discordant"),
                                     pair(pattern="against")])
        self.assertIn("Discordant", result)
        self.assertIn("Convergent against", result)
        self.assertEqual(result.count("Convergent for"), 1)

    def test_premature_or_invalid_judgments_fail(self):
        for row in [pair(fit="different"), pair(data="shared"), pair(methods="same"),
                    pair(bias="unknown"), pair(bias="shared"), pair(pattern="na"),
                    pair(pattern="significant"), pair(data="na")]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                check.decision(row)


class PilotTests(unittest.TestCase):
    def setUp(self):
        self.inputs = check.inputs()
        self.claims, self.lines, self.pairs, self.evidence, self.comparisons = self.inputs

    def test_report_reproduces_without_source_cache(self):
        report = check.render(*self.inputs)
        self.assertEqual(report.encode(), (check.HERE / "PILOT.md").read_bytes())
        for oid in self.evidence:
            self.assertIn(check.link(oid), report)
        self.assertNotIn("Convergent for", report)
        self.assertIn("P04c", report)
        self.assertIn("P05c", report)

    def test_duplicate_or_lost_results_fail(self):
        original = self.lines.pop()
        with self.assertRaisesRegex(ValueError, "Missing or extra evidence"):
            check.validate(*self.inputs)
        self.lines.extend([original, original])
        with self.assertRaisesRegex(ValueError, "Duplicate obs_id"):
            check.validate(*self.inputs)

    def test_cross_question_reassignment_fails(self):
        self.lines[0]["claim"] = "T02"
        with self.assertRaisesRegex(ValueError, "Wrong claim"):
            check.validate(*self.inputs)

    def test_no_reversed_duplicates(self):
        first = self.pairs[0]
        self.pairs.append(dict(first, left=first["right"], right=first["left"]))
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            check.validate(*self.inputs)

    def test_all_comparisons_required_with_third_candidate(self):
        next(r for r in self.lines if r["obs_id"] == "P02-P12")["role"] = "related"
        with self.assertRaisesRegex(ValueError, "Unreviewed pairs"):
            check.validate(*self.inputs)

    def test_related_result_cannot_be_promoted_silently(self):
        self.pairs[0].update(pair())
        with self.assertRaisesRegex(ValueError, "Unjustified target match"):
            check.validate(*self.inputs)

    def test_shared_family_cannot_be_declared_independent(self):
        first = self.pairs[0]
        first.update(pair())
        next(r for r in self.lines if r["obs_id"] == first["right"])["role"] = "target"
        self.evidence[first["right"]]["study"] = self.evidence[first["left"]]["study"]
        with self.assertRaisesRegex(ValueError, "Shared study family"):
            check.validate(*self.inputs)

    def test_repeated_approach_cannot_be_declared_distinct(self):
        self.pairs[1].update(pair())
        next(r for r in self.lines if r["obs_id"] == "P04-H6")["role"] = "target"
        with self.assertRaisesRegex(ValueError, "Repeated method"):
            check.validate(*self.inputs)


if __name__ == "__main__":
    unittest.main()
