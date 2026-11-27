import copy
import json
import unittest
from pathlib import Path
from validate_plan import validate


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((Path(__file__).resolve().parents[1] / "examples/hero-plan.json").read_text())

    def test_example(self):
        self.assertEqual(validate(self.plan), [])

    def test_production(self):
        self.plan["environment"] = "production"
        self.assertTrue(validate(self.plan))

    def test_publish(self):
        self.plan["publish"] = True
        self.assertTrue(validate(self.plan))

    def test_duplicate(self):
        self.plan["operations"].append(copy.deepcopy(self.plan["operations"][0]))
        self.assertTrue(validate(self.plan))

    def test_unknown_type(self):
        self.plan["operations"][1]["content_type"] = "Unknown"
        self.assertTrue(validate(self.plan))

    def test_wrong_status(self):
        self.plan["status"] = "approved"
        self.assertTrue(validate(self.plan))

    def test_malformed(self):
        self.assertTrue(validate([]))

    def test_unknown_operation(self):
        self.plan["operations"].append({"kind": "delete", "name": "Hero Banner"})
        self.assertTrue(validate(self.plan))
