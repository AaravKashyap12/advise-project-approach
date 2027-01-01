**I wouldn’t start a new cluster on `ingress-nginx`.** The Kubernetes project says its maintenance ends in **March 2026**, with no later bug fixes or security updates; Helm charts and images will remain available, but availability of artifacts isn’t ongoing support. [Kubernetes retirement announcement](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/) (checked Jan 1, 2027)

For six small services and 2,000 users, choose the simplest controller that fits your hosting environment. My default would be your cloud provider’s managed ingress or Gateway option, if it supports your needed features and fits your budget. If you want a portable, self-managed setup, **Traefik with Gateway API** is a reasonable starting point: its current docs describe Gateway API support, and the API’s core resources such as `Gateway` and `HTTPRoute` are GA. [Traefik Gateway API docs](https://doc.traefik.io/traefik/reference/routing-configuration/kubernetes/gateway-api/), [Gateway API project](https://github.com/kubernetes-sigs/gateway-api)

The main alternatives are:

- **Traefik + Gateway API:** a straightforward self-managed option; check that its supported filters and extensions cover your routing needs.
- **NGINX Gateway Fabric:** worth considering if you want to stay with NGINX and use Gateway API. NGINX’s current Kubernetes site lists it as an active implementation, but it is a separate product from community `ingress-nginx`. [NGINX Kubernetes projects](https://kubernetes.nginx.org/index.html)
- **Provider-managed controller:** may reduce what your two developers need to operate, but ties routing to that provider and may add costs. I can’t compare monthly costs without your provider and traffic estimate.

The decision could change if you need a specific `ingress-nginx` annotation, TCP/UDP behavior, or controller feature: check support in the candidate implementation before committing. For your first rollout, install one candidate in a non-production cluster and verify TLS, redirects, health checks, and any special routes you need; then confirm its operational cost and upgrade path with your provider.

This recommendation is based on your team size and service count, not measured traffic or a review of your manifests. I haven’t checked which cloud or Kubernetes distribution you’re using, so I can’t make a provider-specific choice.