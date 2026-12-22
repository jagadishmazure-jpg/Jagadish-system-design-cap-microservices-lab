# System Design Part 1 - CAP Theorem and Microservices (Concert Ticket App)

By Aventure Cloud

Network partition selling seat B12 on both sides: consistency vs availability choice and conflict detection, plus microservice discovery, independent scaling and deploys for NorthHarvest Tickets.

Fictional data only: NorthHarvest Tickets, seat B12, example domains/IPs.
Offline, standard-library-only Python. No API keys, no cloud resources,
nothing deployed. This is a teaching simulation, not production code.

Companion: System Design Part 2 covers related building blocks from a
general platform angle; this lab stays specific to the concert ticket app.

## Run

```bash
PYTHONPATH=src python3 -m cap_microservices   # demo
python3 eval_gate.py              # eval gate (bypass + reject cases)
python3 -m pytest -q              # 10 tests
```

## Demo output (real run)

```text
partition, availability mode:
  node-a sold B12 to fan-1
  node-b sold B12 to fan-2
conflicts on heal: [{'seat': 'B12', 'node_a': 'sold:fan-1', 'node_b': 'sold:fan-2', 'resolution': 'manual refund/rebook required'}]
consistency mode: node-c: refusing sale during partition (consistency over availability)
booking capacity after independent scale: 1000 rps
events capacity unchanged: 200 rps
payments deployed independently: v2 | booking still: v1
```

## Eval gate output (real run)

```text
PASS consistency mode: no seat sale during partition (double-sell impossible)
PASS availability mode conflict surfaced on heal, never silently merged
PASS unknown service discovery rejected
EVAL GATE: PASS
```

## Key ideas

- During a partition: refuse writes (consistency) or accept and reconcile (availability).
- Seat inventory leans consistency: a double-sold seat is a real-world failure.
- Microservices scale and deploy independently (booking hot, events quiet).
- Service discovery replaces hard-coded addresses; unknown services fail loudly.

## Honest limits

- Simulation only: in-memory state, no network, no database, no deployment.
- Numbers come from the deterministic demo/tests above, not benchmarks.
- 10 self-written regression tests covering the behaviours in
  `tests/test_core.py` and the reject cases in `eval_gate.py`.

## Layout

- `src/cap_microservices/core.py` - implementation
- `src/cap_microservices/__main__.py` - demo (`python -m cap_microservices`)
- `tests/test_core.py` - pytest suite
- `eval_gate.py` - gate script, exits non-zero on any failed check
- `knowledge/notes.md` - study notes
