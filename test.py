from gate import evaluate

s = dict(enabled=True, age_ms=1, qty=2, ask_cents=100, open_cents=50, limit_cents=20050)
assert evaluate(s) == "allow"
for change in [
    dict(enabled=1),
    dict(qty=True),
    dict(age_ms=-1),
    dict(age_ms=1001),
    dict(limit_cents=20049),
    dict(ask_cents=0),
    dict(qty=float("nan")),
]:
    assert evaluate(s | change) != "allow"
assert evaluate({}) != "allow"
