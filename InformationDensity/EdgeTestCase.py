query = "how to reduce API latency in high traffic systems"

docs = [ 
    """Using asynchronous I/O can significantly reduce API latency by allowing concurrent request handling instead of blocking execution. Implementing response caching for frequently accessed data avoids repeated computation and network calls. Additionally, batching multiple requests into a single call reduces overhead and improves throughput.""",
    """Caching reduces API latency by avoiding repeated computation and network calls. API latency can be reduced by using caching to prevent redundant processing. By storing previously computed results, caching helps minimize repeated work and lowers latency. Reducing redundant operations through caching is an effective way to decrease API response time. Using cached responses instead of recomputing results helps improve API performance and latency.""",
    """Improving API performance is an important consideration when designing scalable systems, and there are several general approaches that can be taken to make systems more efficient and responsive in practice. One commonly discussed idea is to make systems faster by reducing delays and improving how requests are handled, which can involve thinking about how operations are structured and executed. In many cases, developers aim to ensure that systems are capable of handling multiple things at once in a smooth and effective manner, which is often associated with better performance outcomes. Another broadly accepted concept is that avoiding unnecessary repeated work can be beneficial, as doing the same thing again and again may lead to inefficiencies over time. Similarly, combining multiple operations together instead of handling them separately is often considered a useful strategy in improving overall system behavior. These general practices, when considered together, can contribute to better system efficiency and improved responsiveness, even though the exact implementation details may vary depending on the specific use case and environment.""",
    """Caching reduces API latency by avoiding repeated computation and network calls."""
]

"""

Model : gemini-2.5-flash-lite

Total documents: 4 | Batch size: 10 | Total batches: 1
Total evaluation time: 8.96 seconds
Text Chunk 0 | ID: 8.0 | Fluff: 2.0 | Rep: 2.0
Text Chunk 1 | ID: 3.0 | Fluff: 7.0 | Rep: 9.0
Text Chunk 2 | ID: 2.0 | Fluff: 9.0 | Rep: 6.0
Text Chunk 3 | ID: 4.0 | Fluff: 6.0 | Rep: 4.0

Model : gemini-2.5-flash

Total documents: 4 | Batch size: 10 | Total batches: 1
Total evaluation time: 8.02 seconds
Text Chunk 0 | ID: 9.0 | Fluff: 1.0 | Rep: 1.0
Text Chunk 1 | ID: 4.0 | Fluff: 7.0 | Rep: 9.0
Text Chunk 2 | ID: 2.0 | Fluff: 9.0 | Rep: 7.0
Text Chunk 3 | ID: 9.0 | Fluff: 0.0 | Rep: 0.0

"""