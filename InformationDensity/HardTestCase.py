query = "how to reduce API latency in high traffic systems"

docs = [
    # --- Fluff-heavy chunks ---
    """When we talk about API latency, it's kind of one of those things where, you know, everyone has an opinion,
    and it's not always very clear what exactly is causing the issue. I mean, sometimes it's the server, sometimes
    it's the network, and sometimes it's just like everything together in a way. So yeah, people often try different
    things, like scaling or caching or whatever, but it's not always obvious what really works best in practice.
    At the end of the day, it's sort of a mix of factors and depends on the situation quite a bit.""",

    """API performance is something that developers think about a lot, but at the same time, it's kind of confusing.
    Like, you might think adding more servers will help, and sometimes it does, but other times it doesn't really
    make a big difference. And then there’s also things like databases and queries and stuff, which can also slow
    things down, so it's not just one thing. Overall, it's just a complex topic with many moving parts involved.""",

    """In many systems, latency becomes a concern when traffic increases, but it's not always straightforward to
    understand why that happens. You might look at logs, metrics, dashboards, and so on, but even then it's kind
    of tricky to pinpoint the exact issue. Sometimes people optimize one part of the system, only to find another
    bottleneck somewhere else, which makes the whole thing feel like an ongoing process rather than a one-time fix.""",

    """Scaling APIs horizontally is often mentioned as a solution, and while that is true in some sense, it's also
    not the full story. There are cases where adding more servers doesn't reduce latency significantly because the
    bottleneck lies elsewhere. So it's like, you know, you fix one thing but another thing becomes the problem, and
    that’s just how these systems tend to behave in real-world scenarios.""",

    """A lot of discussions around API optimization include terms like caching, load balancing, and optimization,
    but in practice, it's not always clear how much impact each of these has. Developers often experiment with
    different approaches, measure results, and then iterate, which can take time. So yeah, it's kind of an
    iterative process without a single clear solution that works for every case.""",

    """When dealing with high traffic systems, engineers often feel like they are constantly chasing performance
    improvements. One day it's the database, another day it's the network, and sometimes it's something unexpected.
    This makes it difficult to come up with a clear strategy because the system behavior can change depending on
    usage patterns and other external factors.""",

    """It's interesting how latency issues can sometimes appear suddenly, even if the system was working fine
    before. This could be due to increased traffic or maybe changes in user behavior, but it's not always obvious.
    So teams end up spending time investigating, testing different hypotheses, and gradually improving things over time.""",

    # --- Mixed (semi-informative) ---
    """API latency can often be reduced by introducing caching layers, especially for read-heavy endpoints.
    However, improper cache invalidation strategies can lead to stale data being served, which introduces
    correctness issues. Therefore, caching must be applied selectively with a clear understanding of data
    update patterns and consistency requirements.""",

    """Horizontal scaling distributes incoming requests across multiple servers using a load balancer.
    While this can increase throughput, it does not always reduce latency if the bottleneck lies in a shared
    resource such as a database. In such cases, optimizing the database or introducing read replicas may
    provide better results.""",

    """Database queries are a common source of latency in API systems. Unoptimized queries, missing indexes,
    and excessive joins can significantly increase response times. Profiling queries and adding appropriate
    indexing strategies are often necessary steps to improve performance.""",

    """Network latency also plays a critical role in API performance, especially for globally distributed users.
    Techniques such as CDN usage and edge computing can reduce the physical distance between clients and servers,
    thereby improving response times for end users.""",

    # --- High information density ---
    """Reducing API latency in high-throughput systems requires identifying bottlenecks across the request lifecycle,
    including network overhead, application processing time, and database access. Profiling tools such as distributed
    tracing systems enable engineers to measure latency contributions at each stage. Once bottlenecks are identified,
    optimizations such as query indexing, connection pooling, and asynchronous processing can be applied systematically.""",

    """In large-scale systems, caching strategies such as write-through, write-back, and cache-aside significantly
    impact both latency and consistency. Cache-aside is commonly used due to its flexibility, but requires careful
    handling of cache invalidation to avoid stale reads. Combining caching with TTL (time-to-live) policies and
    versioning mechanisms can improve reliability while maintaining low latency.""",

    """Load balancing algorithms such as round-robin, least connections, and latency-aware routing influence how
    requests are distributed across servers. Latency-aware load balancing dynamically routes traffic to the fastest
    responding nodes, improving overall system responsiveness under variable load conditions.""",

    """Asynchronous processing using message queues decouples request handling from heavy background tasks.
    By offloading non-critical operations to worker systems, APIs can return responses faster, thereby reducing
    perceived latency. Systems like task queues and event-driven architectures are commonly used for this purpose.""",

    """Connection pooling reduces the overhead of establishing new database connections for each request.
    By reusing existing connections, systems can significantly reduce latency and improve throughput, especially
    under high concurrency conditions where connection setup cost becomes non-trivial.""",

    """Rate limiting and backpressure mechanisms protect systems from overload by controlling incoming request rates.
    Without such mechanisms, excessive traffic can saturate resources, leading to increased latency and eventual
    system failure. Properly configured rate limiting ensures system stability while maintaining acceptable performance.""",

    """Batching and request aggregation techniques reduce the number of network calls by combining multiple operations
    into a single request. This minimizes overhead associated with network round trips and improves overall efficiency,
    particularly in microservices architectures where inter-service communication is frequent.""",

    """Docker is a containerization platform that packages applications along with their dependencies into lightweight, portable units called containers. It uses a layered filesystem and images to efficiently build and share environments across systems. Containers run on a shared OS kernel but remain isolated from each other, ensuring consistency and security. This allows developers to build once and run applications reliably across different machines and environments."""
]

"""
Information Density Scores:

Total evaluation time: 14.60 seconds

Text Chunk 1 | ID: 3.0 | Fluff: 8.0 | Rep: 3.0
Text Chunk 2 | ID: 3.0 | Fluff: 7.0 | Rep: 3.0
Text Chunk 3 | ID: 4.0 | Fluff: 6.0 | Rep: 4.0
Text Chunk 4 | ID: 3.0 | Fluff: 7.0 | Rep: 3.0
Text Chunk 5 | ID: 2.0 | Fluff: 8.0 | Rep: 2.0
Text Chunk 6 | ID: 2.0 | Fluff: 8.0 | Rep: 2.0
Text Chunk 7 | ID: 8.0 | Fluff: 2.0 | Rep: 1.0
Text Chunk 8 | ID: 9.0 | Fluff: 1.0 | Rep: 1.0
Text Chunk 9 | ID: 9.0 | Fluff: 1.0 | Rep: 1.0
Text Chunk 10 | ID: 8.0 | Fluff: 2.0 | Rep: 1.0
Text Chunk 11 | ID: 10.0 | Fluff: 0.0 | Rep: 0.0
Text Chunk 12 | ID: 10.0 | Fluff: 0.0 | Rep: 1.0
Text Chunk 13 | ID: 9.0 | Fluff: 1.0 | Rep: 0.0
Text Chunk 14 | ID: 9.0 | Fluff: 1.0 | Rep: 1.0
Text Chunk 15 | ID: 9.0 | Fluff: 1.0 | Rep: 1.0
Text Chunk 16 | ID: 8.0 | Fluff: 2.0 | Rep: 1.0
Text Chunk 17 | ID: 8.0 | Fluff: 2.0 | Rep: 1.0
Text Chunk 18 | ID: 10.0 | Fluff: 0.0 | Rep: 0.0

Analysis:
-> Very Good results

"""