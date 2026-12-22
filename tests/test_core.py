import pytest
from cap_microservices.core import CapError, Node, heal_partition, make_registry


def test_availability_double_sell_conflict():
    a,b=Node("a"),Node("b"); a.partitioned=b.partitioned=True
    a.sell("B12","fan-1"); b.sell("B12","fan-2")
    conflicts=heal_partition(a,b)
    assert len(conflicts)==1 and conflicts[0]["seat"]=="B12"
def test_consistency_refuses_sale():
    n=Node("n",mode="consistency"); n.partitioned=True
    with pytest.raises(CapError): n.sell("B12","fan-1")
def test_no_partition_normal_sale():
    assert "sold" in Node("n",mode="consistency").sell("B12","fan-1")
def test_double_sell_same_node_rejected():
    n=Node("n"); n.sell("B12","fan-1")
    with pytest.raises(CapError): n.sell("B12","fan-2")
def test_heal_no_conflict_when_agree():
    assert heal_partition(Node("a"),Node("b"))==[]
def test_discovery_found():
    assert make_registry().discover("booking").name=="booking"
def test_discovery_unknown_rejected():
    with pytest.raises(CapError): make_registry().discover("ghost")
def test_independent_scale():
    reg=make_registry(); reg.scale("booking",10)
    assert reg.discover("booking").capacity_rps==1000
    assert reg.discover("events").capacity_rps==200
def test_independent_deploy():
    reg=make_registry(); reg.deploy("payments","v2")
    assert reg.discover("payments").version=="v2" and reg.discover("booking").version=="v1"
def test_scale_below_one_rejected():
    with pytest.raises(CapError): make_registry().scale("booking",0)
