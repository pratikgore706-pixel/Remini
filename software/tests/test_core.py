import unittest
from software.context_engine.proximity import Observation, estimate_room
from software.sensor_processing.normalize import normalize_sample
from software.sensor_processing.activity import ImuVector, extract_features, heuristic_activity
from software.decision_engine.prompts import Prompt, PromptManager
from software.decision_engine.washroom import WashroomDecision, update_washroom
from software.communication.events import DeviceHealth, health_is_degraded

class CoreTests(unittest.TestCase):
    def test_normalization_rejects_stale(self):
        self.assertFalse(normalize_sample("imu", 1, {"x": 1.0}, "g", 10).valid)
    def test_proximity_ambiguous_and_dominant(self):
        amb = [Observation("a", -60, 8), Observation("a", -62, 9), Observation("b", -61, 8), Observation("b", -60, 9)]
        self.assertIsNone(estimate_room(amb, 10).room_id)
        clear = [Observation("a", -45, 8), Observation("a", -46, 9), Observation("b", -75, 8), Observation("b", -74, 9)]
        self.assertEqual("a", estimate_room(clear, 10).room_id)
    def test_activity_features_are_not_classifier_claims(self):
        samples = [ImuVector(0, 0, 1, 0, 0, 0), ImuVector(0.2, 0, 1, 5, 0, 0)]
        features = extract_features(samples)
        self.assertEqual(2.0, features["sample_count"])
        self.assertIn(heuristic_activity(features), {"moving", "low_motion"})
    def test_prompt_cooldown_and_snooze(self):
        mgr = PromptManager(); p = Prompt("water", "Have some water", 1, cooldown_s=10)
        self.assertEqual(p, mgr.select([p], None, 1, 0)); mgr.mark_shown(p, 0)
        self.assertIsNone(mgr.select([p], None, 1, 1))
        mgr.snooze(11, 30); self.assertIsNone(mgr.select([p], None, 1, 12))
    def test_washroom_requires_confirmation_and_ignores_invalid(self):
        s = WashroomDecision()
        update_washroom(s, 400, True, 500, 700, 2)
        update_washroom(s, None, False, 500, 700, 2)
        self.assertFalse(s.light_on)
        update_washroom(s, 400, True, 500, 700, 2)
        self.assertTrue(s.light_on)
    def test_health(self):
        self.assertTrue(health_is_degraded(DeviceHealth("band", True, 0.1)))

if __name__ == "__main__": unittest.main()
