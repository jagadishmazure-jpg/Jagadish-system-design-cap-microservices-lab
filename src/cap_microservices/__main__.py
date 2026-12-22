from .core import CapError, Node, heal_partition, make_registry


def main():
    a,b=Node("node-a"),Node("node-b"); a.partitioned=b.partitioned=True
    print("partition, availability mode:")
    print(" ",a.sell("B12","fan-1")); print(" ",b.sell("B12","fan-2"))
    print("conflicts on heal:",heal_partition(a,b))
    c=Node("node-c",mode="consistency"); c.partitioned=True
    try: c.sell("B12","fan-3")
    except CapError as e: print("consistency mode:",e)
    reg=make_registry(); reg.scale("booking",10)
    print("booking capacity after independent scale:",reg.discover("booking").capacity_rps,"rps")
    print("events capacity unchanged:",reg.discover("events").capacity_rps,"rps")
    reg.deploy("payments","v2")
    print("payments deployed independently:",reg.discover("payments").version,
          "| booking still:",reg.discover("booking").version)
if __name__=="__main__": main()
