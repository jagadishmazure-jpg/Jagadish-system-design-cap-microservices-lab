"""CAP partition behaviour + microservice registry/scale/deploy simulation."""
from dataclasses import dataclass, field


class CapError(Exception): pass
@dataclass
class Node:
    name: str
    seats: dict = field(default_factory=lambda: {"B12":"available"})
    partitioned: bool = False
    mode: str = "availability"
    def sell(self,seat,buyer):
        if self.partitioned and self.mode=="consistency":
            raise CapError(f"{self.name}: refusing sale during partition (consistency over availability)")
        if self.seats.get(seat)!="available":
            raise CapError(f"{self.name}: seat {seat} not available")
        self.seats[seat]=f"sold:{buyer}"
        return f"{self.name} sold {seat} to {buyer}"
def heal_partition(a,b):
    a.partitioned=b.partitioned=False; conflicts=[]
    for seat in set(a.seats)|set(b.seats):
        va,vb=a.seats.get(seat),b.seats.get(seat)
        if va!=vb and va and vb and va.startswith("sold") and vb.startswith("sold"):
            conflicts.append({"seat":seat,"node_a":va,"node_b":vb,
                              "resolution":"manual refund/rebook required"})
    return conflicts
@dataclass
class Service:
    name: str; version: str = "v1"; replicas: int = 1; rps_per_replica: int = 200
    @property
    def capacity_rps(self): return self.replicas*self.rps_per_replica
@dataclass
class Registry:
    services: dict = field(default_factory=dict)
    def register(self,service): self.services[service.name]=service
    def discover(self,name):
        if name not in self.services: raise CapError(f"service discovery: unknown service {name}")
        return self.services[name]
    def scale(self,name,replicas):
        if replicas<1: raise CapError("replicas must be >= 1")
        svc=self.discover(name); svc.replicas=replicas; return svc
    def deploy(self,name,version):
        svc=self.discover(name); svc.version=version; return svc
def make_registry():
    reg=Registry()
    for name,rps in [("events",200),("booking",100),("payments",100),("notifications",300)]:
        reg.register(Service(name,rps_per_replica=rps))
    return reg
