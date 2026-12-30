# risk-gate

Check quote age and long-option premium exposure before a simulated order.

## Try it

Run a hypothetical premium check. Exit 0 means the supplied snapshot passes these checks only.

```sh
echo '{"enabled":true,"age_ms":1,"qty":2,"ask_cents":100,"open_cents":50,"limit_cents":20050}' | python gate.py
```

The caller supplies quote age, current premium exposure and limit. Rejects ages over one second and invalid required fields. Assumes multiplier 100, excludes fees. No state reservation, trusted clock, portfolio controls or broker connection. Never use as a live order authorization system.

## Verify

From the repository root with Python 3.11+, run `python test.py`. Examples are synthetic. Research preview, not trading advice.

[Terminal Gravity](https://github.com/tgv-trading)
