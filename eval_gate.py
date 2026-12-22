import pathlib
import sys

sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
from cap_microservices.core import CapError, Node, heal_partition, make_registry

for n in (Node("a",mode="consistency"),Node("b",mode="consistency")):
    n.partitioned=True
    try:
        n.sell("B12","fan-x"); raise SystemExit("FAIL sale allowed during partition in consistency mode")
    except CapError: pass
print("PASS consistency mode: no seat sale during partition (double-sell impossible)")
x,y=Node("x"),Node("y"); x.partitioned=y.partitioned=True
x.sell("B12","fan-1"); y.sell("B12","fan-2")
conflicts=heal_partition(x,y)
assert conflicts and "manual" in conflicts[0]["resolution"]
print("PASS availability mode conflict surfaced on heal, never silently merged")
try:
    make_registry().discover("ghost"); raise SystemExit("FAIL unknown service discovered")
except CapError: print("PASS unknown service discovery rejected")
print("EVAL GATE: PASS")
