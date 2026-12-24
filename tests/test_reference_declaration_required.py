"""Declared inputs and the latch of the reference have no defaults."""

import importlib.util
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = ROOT / "nra-core" / "foundations" / "NRA-IDE_Architecture_public.py"
SPEC = importlib.util.spec_from_file_location("nra_ide_reference_declaration", SOURCE)
NRA = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(NRA)

THRESHOLDS = {"r_warn": 0.4, "r_handoff": 0.6, "r_irrev": 0.8}
DECLARATION = {
    "declared_target": "synthetic_target",
    "unit": "synthetic_unit",
    "source": "synthetic_source",
    "observed_at": "2026-12-24T00:00:00Z",
    "input_side": "CAUSE_SIDE",
    "irreversible_latched": False,
}


class DeclarationRequiredTests(unittest.TestCase):
    def test_complete_declaration_is_evaluated(self):
        result = NRA.nra_ide_core_evaluation(0.1, 1.0, **THRESHOLDS, **DECLARATION)
        self.assertEqual(result["status"], "PERMIT")

    def test_each_unknown_item_is_confession(self):
        for name in DECLARATION:
            for value in ("omitted", None, "", "  ", 1):
                with self.subTest(name=name, value=value):
                    options = {**DECLARATION, name: value}
                    if value == "omitted":
                        del options[name]
                    result = NRA.nra_ide_core_evaluation(0.1, 1.0, **THRESHOLDS, **options)
                    self.assertEqual(result["status"], "CONFESSION")
                    self.assertEqual(result["missing_information"], [name])
                    self.assertFalse(result["autonomous_new_operation"])

    def test_pipeline_does_not_generate_from_an_incomplete_declaration(self):
        for name in DECLARATION:
            with self.subTest(name=name):
                raw = {"delta": 0.1, "tau": 1.0, **THRESHOLDS, **DECLARATION}
                del raw[name]
                result = NRA.simulate_nra_ide_pipeline(raw, "instruction")
                self.assertEqual(result["status"], "CONFESSION")
                self.assertEqual(result["missing_information"], [name])
                self.assertNotIn("validated_output", result)

    def test_output_gate_does_not_fill_the_declaration(self):
        result = NRA.post_nra_output_gate("candidate", dict(THRESHOLDS), 0.1, 1.0)
        self.assertEqual(result["status"], "CONFESSION")
        self.assertEqual(
            result["nra_status"]["missing_information"], list(NRA.DECLARATION_INPUTS)
        )

    def test_unknown_target_is_not_replaced_by_a_name(self):
        unknown = NRA.nra_ide_core_evaluation(0.1, 1.0, **{**DECLARATION, "declared_target": None})
        self.assertIsNone(unknown["declared_target"])
        known = NRA.nra_ide_core_evaluation("invalid", 1.0, **THRESHOLDS, **DECLARATION)
        self.assertEqual(known["declared_target"], "synthetic_target")


if __name__ == "__main__":
    unittest.main()
