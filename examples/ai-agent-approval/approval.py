"""Local reference workflow. The agent can only propose a stay."""
from dataclasses import dataclass, asdict
import json
import sqlite3
import time
from uuid import uuid4


@dataclass(frozen=True)
class Stay:
    hotel: str
    arrival: str
    departure: str
    price_eur_cents: int

    def snapshot(self):
        return json.dumps(asdict(self), sort_keys=True)


class Gate:
    def __init__(self, path=":memory:", clock=time.time):
        self.clock = clock
        self.db = sqlite3.connect(path)
        self.db.execute("""CREATE TABLE IF NOT EXISTS requests(
            id TEXT PRIMARY KEY, owner TEXT, terms TEXT, deadline REAL, state TEXT)""")

    def propose(self, owner, stay):
        key = uuid4().hex
        with self.db:
            self.db.execute("INSERT INTO requests VALUES(?,?,?,?, 'pending')",
                            (key, owner, stay.snapshot(), self.clock() + 300))
        return key

    def review(self, key, user):
        row = self.db.execute(
            "SELECT terms FROM requests WHERE id=? AND owner=? AND state='pending' AND deadline>?",
            (key, user, self.clock())).fetchone()
        if not row:
            raise PermissionError("No active proposal for this user")
        return Stay(**json.loads(row[0]))

    def _move(self, key, user, stay, before, after):
        with self.db:
            cursor = self.db.execute("""UPDATE requests SET state=?
                WHERE id=? AND owner=? AND terms=? AND state=? AND deadline>?""",
                (after, key, user, stay.snapshot(), before, self.clock()))
            if cursor.rowcount != 1:
                raise PermissionError("Request unavailable or terms changed")

    def decide(self, key, user, displayed, *, approve):
        if type(approve) is not bool:
            raise ValueError("Explicit boolean decision required")
        self._move(key, user, displayed, "pending", "approved" if approve else "declined")

    def claim(self, key, user, current):
        self._move(key, user, current, "approved", "claimed")
        return key, current


if __name__ == "__main__":
    gate = Gate()
    guest = "demo"
    quote = Stay("Demo Hotel", "2030-05-12", "2030-05-14", 24800)
    request = gate.propose(guest, quote)
    shown = gate.review(request, guest)
    print(shown.hotel, shown.arrival, "to", shown.departure,
          f"EUR {shown.price_eur_cents / 100:.2f}")
    ok = input("Type YES to approve this demo stay: ") == "YES"
    gate.decide(request, guest, shown, approve=ok)
    if ok:
        gate.claim(request, guest, quote)
        print("Claimed once. No reservation sent.")
    else:
        print("Declined.")
