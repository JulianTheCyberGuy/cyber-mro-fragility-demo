# Cyber MRO Fragility Demo

An educational, cybersecurity-themed Python demo showing how Abstract Base Classes (ABCs), mixins, and Method Resolution Order (MRO) interact — and how fragile class trees can form when multiple inheritance relies on mixin ordering.

This project uses a safe in-memory simulation (no sockets, no real scanning).

## Files
- `csclasses.py` — classes (ABCs, mixins, probes, target simulation)
- `main.py` — runs demo and prints MRO + results

## Run
```bash
python3 main.py
