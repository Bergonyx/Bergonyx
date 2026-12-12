from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from tempfile import TemporaryDirectory
import unittest

from approval import Gate, Stay


class ApprovalTests(unittest.TestCase):
    def setUp(self):
        self.now = 100
        self.g = Gate(clock=lambda: self.now)
        self.q = Stay("Example", "2030-01-01", "2030-01-02", 12500)
        self.k = self.g.propose("guest", self.q)
        self.args = self.k, "guest", self.q
        self.addCleanup(self.g.db.close)

    def test_pending(self):
        self.assertEqual(self.g.review(self.k, "guest"), self.q)
        self.assertRaises(PermissionError, self.g.claim, *self.args)

    def test_other_user(self):
        self.assertRaises(PermissionError, self.g.review, self.k, "other")
        self.assertRaises(PermissionError, self.g.decide, self.k, "other", self.q, approve=True)

    def test_declined(self):
        self.g.decide(*self.args, approve=False)
        self.assertRaises(PermissionError, self.g.claim, *self.args)

    def test_expiration(self):
        self.g.decide(*self.args, approve=True)
        self.now += 300
        self.assertRaises(PermissionError, self.g.claim, *self.args)

    def test_changed_terms(self):
        self.g.decide(*self.args, approve=True)
        for field, value in (("price_eur_cents", 12501), ("arrival", "2030-01-02"),
                             ("hotel", "Another"), ("departure", "2030-01-04")):
            self.assertRaises(PermissionError, self.g.claim, self.k, "guest",
                              replace(self.q, **{field: value}))

    def test_explicit_decision(self):
        self.assertRaises(ValueError, self.g.decide, *self.args, approve="false")

    def test_one_claim_across_two_connections(self):
        with TemporaryDirectory() as folder:
            path = folder + "/demo.db"
            gate = Gate(path)
            key = gate.propose("guest", self.q)
            gate.decide(key, "guest", self.q, approve=True)
            gate.db.close()

            def attempt(_):
                worker = Gate(path)
                try:
                    worker.claim(key, "guest", self.q)
                    return True
                except PermissionError:
                    return False
                finally:
                    worker.db.close()

            with ThreadPoolExecutor(2) as pool:
                self.assertEqual(sum(pool.map(attempt, range(2))), 1)
