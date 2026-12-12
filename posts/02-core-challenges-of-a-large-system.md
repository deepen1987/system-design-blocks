# What Are the Core Challenges of a Large System?

A system with a few hundred or a couple of thousand users can literally work with a single server and a single DB.
But as we enter the large system space, this changes, as we get hit with the core issues below, which drive the system design:

**Too Many Requests** - To envision too many requests, consider a shop where there is only 1 attendant, but it’s a popular shop, so there are 10s - 100s of customers. So either the customers will be unhappy in the end or the shop attendant will be exhausted.

Technical example: Horizontal Scaling of Servers (Adding more attendants)

**Too Much Data** - To envision this, think you have a single bucket to store apples when you go apple picking, but you picked 3 buckets’ worth of apples. Result: no place to store enough data.

Technical example: Horizontal Scaling of Database with Sharding

**Slow Responses** - To envision this, just think of any call center for a bank or shop where you wait and wait and wait as the agent hops through different departments before giving you final response.

Technical example: Long-running tasks

**Stale Data** (this is a byproduct of trying to fix the above 3 problems) - To envision this, think of the old bookkeeping process of a bank. A joint account holder comes into a bank branch and withdraws money, but before this info is relayed to all branches, the 2nd joint account holder goes to another branch and withdraws money. Now, as the data was stale when the 2nd customer came in, the bank gave away more money than the account was holding.

Technical example: Replication of Data created because of horizontal scaling of DB
