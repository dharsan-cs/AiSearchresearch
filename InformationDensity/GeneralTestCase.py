query = "how to reduce API latency in high traffic systems"

docs = [
    # =========================
    # 🔴 KEYWORD STUFFING (bad)
    # =========================
    """API latency optimization is critical for API latency systems. API latency optimization improves API latency
    by reducing API latency in API latency pipelines. API latency optimization techniques are used in API latency
    environments to ensure API latency performance.""",

    """Caching caching caching improves caching performance in caching systems. API caching reduces caching latency
    using caching layers and caching strategies. Proper caching ensures caching efficiency in caching-heavy systems.""",

    """Database optimization database optimization database optimization is required for database performance.
    Database queries database queries must be optimized using database indexing database indexing techniques.""",

    """Latency latency latency is important for API latency systems. Reducing latency latency latency improves
    latency performance in latency-sensitive applications.""",

    """Load balancing load balancing load balancing distributes load across load balancing systems.
    Load balancing improves load balancing efficiency and load balancing performance.""",

    # =========================
    # 🟡 FLUFF (low info)
    # =========================
    """When we talk about API latency, it's kind of one of those things where it really depends on a lot of factors,
    and it's not always clear what exactly is causing the issue. Sometimes it's fast, sometimes it's slow.""",

    """API performance is something developers think about quite often, but it's not always straightforward.
    There are many moving parts, and it's usually a mix of different things contributing to latency.""",

    """In many systems, latency becomes a concern over time, especially as traffic increases. But figuring out the
    exact cause is often not easy and requires a lot of investigation and experimentation.""",

    """Scaling systems is often discussed as a solution, but in practice, it's not always clear how much impact it
    really has, since other bottlenecks may still exist in the system.""",

    """There are many approaches to improving performance, and teams often try different things before finding
    what works best for their specific use case.""",

    """Sometimes systems perform well, and other times they don't, and it's not always obvious why that happens.
    This makes performance tuning an ongoing process.""",

    """In general, optimizing APIs involves looking at different parts of the system and making improvements
    wherever possible, though results can vary depending on conditions.""",

    """People often use terms like caching, scaling, and optimization, but understanding their real impact
    requires deeper analysis and experimentation.""",

    # =========================
    # 🟠 SEMI-INFORMATIVE
    # =========================
    """Caching can reduce API latency by storing frequently accessed data, but improper invalidation can lead to stale data issues.""",

    """Horizontal scaling distributes requests across servers, improving throughput but not always reducing latency.""",

    """Database queries can slow down APIs if they are not optimized or lack proper indexing.""",

    """Network latency affects response time, especially for users located far from the server.""",

    """Using CDNs can reduce latency by serving content closer to users geographically.""",

    """Monitoring tools help identify performance bottlenecks in distributed systems.""",

    """Retry mechanisms improve reliability but may increase latency under certain conditions.""",

    """Connection pooling reduces overhead of creating database connections repeatedly.""",

    """Batching requests can reduce the number of network calls and improve efficiency.""",

    """Compression reduces payload size and can improve response time over slow networks.""",

    # =========================
    # 🟢 HIGH INFORMATION DENSITY
    # =========================
    """Reducing API latency requires identifying bottlenecks across the request lifecycle, including DNS resolution,
    TLS handshake, application processing, and database access. Profiling each stage helps isolate performance issues.""",

    """Query optimization techniques such as indexing, query rewriting, and execution plan analysis significantly
    reduce database response time in high-load systems.""",

    """Connection pooling minimizes overhead by reusing database connections, which is critical in high-concurrency environments.""",

    """Asynchronous processing decouples request handling from heavy background tasks, improving perceived latency
    and enabling better scalability under load.""",

    """Cache-aside strategy allows applications to load data into cache on demand, balancing performance and consistency.""",

    """Time-to-live (TTL) policies help control cache freshness while maintaining low latency for repeated requests.""",

    """Load balancing strategies like least connections and latency-aware routing dynamically distribute traffic
    based on server performance metrics.""",

    """Rate limiting prevents system overload by controlling incoming traffic, ensuring stable latency under high demand.""",

    """Backpressure mechanisms allow systems to gracefully degrade performance instead of failing under excessive load.""",

    """Message queues enable asynchronous workflows, reducing blocking operations in API request cycles.""",

    """Edge computing reduces latency by processing requests closer to the user, minimizing network round-trip time.""",

    """Distributed tracing provides visibility into request flows, helping identify latency bottlenecks across services.""",

    """Efficient serialization formats like Protocol Buffers reduce payload size and improve transmission speed.""",

    """HTTP/2 and HTTP/3 protocols improve performance through multiplexing and reduced connection overhead.""",

    """Prefetching and lazy loading strategies optimize data retrieval patterns to minimize unnecessary API calls."""
]