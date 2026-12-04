# ADR-0002: Serverless (Lambda) over Kubernetes

**Status:** Accepted

**Context:** The app has low, spiky traffic and a single backend service. The project must be cheap and quick to deploy and tear down.

**Decision:** Deploy the backend on AWS Lambda behind API Gateway and the frontend on S3. Avoid Kubernetes and microservices.

**Consequences:** Pay-per-use cost and little infrastructure to manage. Trade-offs: cold starts and Lambda packaging limits. Revisit if the system grew to multiple services or steady high load.
