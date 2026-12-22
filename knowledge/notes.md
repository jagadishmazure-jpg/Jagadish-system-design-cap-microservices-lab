# Notes - System Design Part 1 - CAP Theorem and Microservices (Concert Ticket App)

By Aventure Cloud

- During a partition: refuse writes (consistency) or accept and reconcile (availability).
- Seat inventory leans consistency: a double-sold seat is a real-world failure.
- Microservices scale and deploy independently (booking hot, events quiet).
- Service discovery replaces hard-coded addresses; unknown services fail loudly.
