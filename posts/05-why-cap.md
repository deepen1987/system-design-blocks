# Why CAP?

Consistency, Availability, Partition Tolerance

It is a mistake to underestimate the importance of the CAP theorem. It is the fundamental block that translates into all the decisions for a distributed system.

![CAP theorem diagram](../images/cap-theorem.png)

This image has 3 choices, but in reality you can only pick 2 between availability and consistency. Partition tolerance is the baseline, as network partitions are inevitable between multi-node or multi-region setups in any system. The trade-off happens between availability and consistency when a system outgrows a single node and a partition happens.

**Consistency:** At its core, it describes whether a read would return the latest write or not.

- **Strong Consistency:** A read will always return the latest write.
  E.g., bank transactions.
- **Eventual Consistency:** A read might return stale data for a short time, until the copies catch up.
  E.g., the number of likes on this post :)

**Availability:** It is the probability of your system being reachable or available for use. It can be measured by the number of 9s per year.

- 99% – 3.65 days of downtime
- 99.5% – 1.8 days of downtime
- 99.9% – 8.8 hours of downtime
- 99.95% – 4.4 hours of downtime
- 99.99% – 52.6 minutes of downtime

```
Availability (%) = (Total time − Downtime) / Total time × 100
```

**Partition Tolerance:** Eventually, as a system grows, it gets split across networks, services, and data. It is the ability of the system to continue to function even with these splits, which could cause messages between systems to be dropped, delayed, or blocked.

**CP:** We sacrifice availability of a system and reject or delay all requests that could cause conflicting or stale data.
E.g., bank transactions.

**AP:** We sacrifice consistency by serving users even if the data is stale.
E.g., a network delay causes the like counter to not go up, so we show fewer likes on a post like this one :)

All 3 of these affect your system design such as latency and throughput.
