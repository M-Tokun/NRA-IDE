"""Latch and channel retention of the reference across input exceptions."""

import importlib.util
import math
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = ROOT / "nra-core" / "foundations" / "NRA-IDE_Architecture_public.py"
SPEC = importlib.util.spec_from_file_location("nra_ide_reference_latch", SOURCE)
NRA = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(NRA)

OPTIONS = {
    "r_warn": 0.4,
    "r_handoff": 0.6,
    "r_irrev": 0.8,
    "declared_target": "synthetic_target",
    "unit": "synthetic_unit",
    "source": "synthetic_source",
    "observed_at": "2026-12-24T00:00:00Z",
    "input_side": "CAUSE_SIDE",
}


def evaluate(delta, tau=1.0, **kwargs):
    return NRA.nra_ide_core_evaluation(delta, tau, **{**OPTIONS, **kwargs})


class LatchRetentionTests(unittest.TestCase):
    exceptions = {
        "nan_delta": ((math.nan, 1.0), {}),
        "negative_delta": ((-0.1, 1.0), {}),
        "tau_zero": ((0.1, 0.0), {}),
        "non_finite_ratio": ((1e308, 1e-308), {}),
        "effect_side": ((0.1, 1.0), {"input_side": "EFFECT_SIDE"}),
        "empty_target": ((0.1, 1.0), {"declared_target": ""}),
        "logging_state": ((0.1, 1.0), {"logging_state": "?"}),
        "communication_state": ((0.1, 1.0), {"communication_state": "?"}),
        "observation_channels": ((0.1, 1.0), {"observation_channels": "?"}),
        "trend": ((0.1, 1.0), {"trend": 1}),
        "alias_conflict": ((0.1, 1.0), {"r_op": 0.7}),
        "missing_threshold": ((0.1, 1.0), {"r_warn": None}),
        "invalid_threshold": ((0.1, 1.0), {"r_warn": "?"}),
        "threshold_order": ((0.1, 1.0), {"r_warn": 0.7}),
    }

    def test_every_input_exception_keeps_the_latch(self):
        for name, (args, options) in self.exceptions.items():
            for latch in (True, False):
                with self.subTest(case=name, latch=latch):
                    result = evaluate(*args, irreversible_latched=latch, **options)
                    self.assertIn(result["status"], {"CONFESSION", "OUT_OF_DESCRIPTION_DOMAIN"})
                    self.assertIs(result["irreversible_latched"], latch)
                    self.assertFalse(result["autonomous_new_judgment"])
                    self.assertFalse(result["autonomous_new_operation"])
                    self.assertEqual(
                        result["execution_authority"],
                        "EXTERNAL_PREDEFINED" if latch else "AUTONOMOUS_CURRENT_PATH",
                    )

    def test_every_input_exception_keeps_the_channels(self):
        channels = [{"sensor_id": "sensor-a", "state": "OBSERVATION_LOST"}]
        supplied = {
            "observation_channels": channels,
            "logging_state": "LOGGING_LOST",
            "communication_state": "COMMUNICATION_LOST",
        }
        for name, (args, options) in self.exceptions.items():
            with self.subTest(case=name):
                result = evaluate(*args, **{**supplied, **options})
                self.assertIn(result["status"], {"CONFESSION", "OUT_OF_DESCRIPTION_DOMAIN"})
                unreadable = {"observation_channels": []}
                for field, value in supplied.items():
                    expected = unreadable.get(field) if field in options else value
                    self.assertEqual(result[field], expected, field)
                self.assertEqual(result["audit_log_route"], result["logging_state"])

    def test_unknown_channel_state_is_not_reported_active(self):
        for value in ("?", None, [], 1):
            for field in ("logging_state", "communication_state"):
                with self.subTest(field=field, value=value):
                    result = evaluate(0.1, **{field: value})
                    self.assertEqual(result["status"], "CONFESSION")
                    self.assertIsNone(result[field])
        result = evaluate(0.1, observation_channels=[{"sensor_id": "s", "state": []}])
        self.assertEqual(result["status"], "CONFESSION")

    def test_pre_gate_keeps_the_channels(self):
        channels = [{"sensor_id": "sensor-a", "state": "OBSERVATION_LOST"}]
        raw = {**OPTIONS, "delta": 0.1, "observation_channels": channels,
               "logging_state": "LOGGING_LOST", "communication_state": "COMMUNICATION_LOST"}
        for case in (raw, {**raw, "tau": 1.0, "input_side": "EFFECT_SIDE"}):
            with self.subTest(case=case):
                result = NRA.pre_nra_input_gate(case)
                self.assertEqual(result["status"], "CONFESSION")
                self.assertEqual(result["observation_channels"], channels)
                self.assertEqual(result["logging_state"], "LOGGING_LOST")
                self.assertEqual(result["communication_state"], "COMMUNICATION_LOST")

    def test_chained_evaluation_does_not_return_to_permit(self):
        for args in ((math.nan, 1.0), (0.1, 0.0)):
            with self.subTest(args=args):
                first = evaluate(0.85)
                lost = evaluate(*args, irreversible_latched=first["irreversible_latched"])
                after = evaluate(0.1, irreversible_latched=lost["irreversible_latched"])
                self.assertEqual(after["status"], "IRREVERSIBLE_TRANSITION")
                self.assertTrue(after["irreversible_latched"])

    def test_unknown_latch_stays_unknown(self):
        for latch in ("yes", 1, None):
            with self.subTest(latch=latch):
                first = evaluate(0.1, irreversible_latched=latch)
                self.assertEqual(first["status"], "CONFESSION")
                self.assertIsNone(first["irreversible_latched"])
                again = evaluate(0.1, irreversible_latched=first["irreversible_latched"])
                self.assertEqual(again["status"], "CONFESSION")

    def test_pre_gate_keeps_the_latch(self):
        for raw in (
            {"delta": 0.1, "irreversible_latched": True},
            {"delta": 0.1, "tau": 1.0, "input_side": "EFFECT_SIDE", "irreversible_latched": True},
        ):
            with self.subTest(raw=raw):
                self.assertIs(NRA.pre_nra_input_gate(raw)["irreversible_latched"], True)
        self.assertIsNone(NRA.pre_nra_input_gate("not a dictionary")["irreversible_latched"])


if __name__ == "__main__":
    unittest.main()
