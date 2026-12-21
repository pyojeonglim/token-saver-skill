For a webhook service getting ~3,000 req/min in bursts, choose **event-driven**: the endpoint verifies and enqueues the webhook immediately, and a worker pool processes it asynchronously. That absorbs spikes, allows independent retries, and lets you scale workers separately from ingestion.

Request/response is simpler and fine when processing is fast and the sender expects synchronous confirmation — but at burst load it turns slow downstream work into timeouts on the sender's side.

The trade-off is real: a queue adds infrastructure, eventual consistency, and harder cross-component tracing. If you need a simple synchronous integration, keep request/response; otherwise use an ingestion endpoint plus a durable queue.
