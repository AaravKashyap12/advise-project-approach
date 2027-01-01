**I wouldn’t start a new cluster with ingress-nginx.** The Kubernetes project retired it in March 2026; existing installs may still run, but they no longer receive fixes or security updates. That makes it a poor foundation for a new production setup, especially for a two-developer team. ([Kubernetes retirement notice](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/), [Kubernetes follow-up](https://kubernetes.io/blog/2026/01/29/ingress-nginx-statement/))

For six services and 2,000 users, the traffic scale itself is modest. The choice is mostly about **who will operate the routing layer**:

- If you’re on a cloud provider, first look at its managed load-balancing or Gateway integration. It can reduce the amount of cluster networking you need to maintain.
- If you need a controller inside the cluster, choose a currently maintained option that supports **Gateway API**. Gateway API is the direction Kubernetes recommends for new setups, though you’ll need to check which implementations and features fit your provider and routing needs. ([Kubernetes Ingress documentation](https://kubernetes.io/docs/concepts/services-networking/ingress/), [Gateway API overview](https://kubernetes.io/docs/concepts/services-networking/gateway/))

Helm is fine for installing the right controller; it doesn’t make ingress-nginx a good choice today. Also weigh whether Kubernetes is worth operating at this stage: a managed app platform may leave your two developers more time for product work.

If you share your cloud provider and whether you need things like WebSockets, custom rewrites, or TCP routing, I can narrow this to a concrete setup.