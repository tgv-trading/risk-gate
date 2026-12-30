import json
import sys


def evaluate(state):
    if type(state) is not dict or state.get("enabled") is not True:
        return "blocked: disabled"
    fields = "age_ms qty ask_cents open_cents limit_cents".split()
    if any(type(state.get(k)) is not int or state[k] < 0 for k in fields):
        return "blocked: invalid input"
    age, qty, ask, used, limit = (state[k] for k in fields)
    if not qty or not ask:
        return "blocked: invalid order"
    if age > 1000:
        return "blocked: stale quote"
    if used + qty * ask * 100 > limit:
        return "blocked: premium limit"
    return "allow"


if __name__ == "__main__":
    verdict = evaluate(json.load(sys.stdin))
    print(verdict)
    sys.exit(verdict != "allow")
