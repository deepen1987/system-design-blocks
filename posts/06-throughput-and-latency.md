# Throughput and Latency

Latency is the amount of time a request takes to complete - it includes both network latency (time it takes to travel) and server latency (time it takes to process a request).

Throughput is the number of requests a server can complete in a given time period, generally per second. The throughput capacity of a single machine is limited by its hardware and can be improved by reducing the amount of work a single request does, or by upgrading the machine.

These two are important when scaling a system as they impact what you serve your customers. The golden aim is to reduce latency and, at the same time, increase throughput.

Common ways to increase throughput -

- Scaling a read-heavy app with replication
- Scaling a write-heavy app with partitioning (shards) and async work (queues)

Common ways to reduce latency -

- Caching frequently accessed data means fewer DB trips, which can cut latency
- CDN nodes are generally closer to users, so storing static data there reduces latency, which would go up because of long network calls
- Multi-region deployment keeps app servers close to users to reduce network latency
- Spare capacity on servers: as a server nears its throughput capacity, queues get longer, and without enough capacity to serve queued requests, latency grows
- Reducing multiple round trips for a single request to cut network latency

![Throughput and latency diagram](../images/throughput-latency.png)
