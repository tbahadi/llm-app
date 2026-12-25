[![CI](https://github.com/tbahadi/llm-app/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/tbahadi/llm-app/actions/workflows/ci.yml)

# llm-app

A small Flask service used to practice SRE work: deploy, test, monitor and recover.

`/ask` is a **stub** that simulates an LLM call (random delay and token count). No real model is called.

## Architecture

```mermaid
flowchart LR
  Dev[git push] --> CI[GitHub Actions] --> GHCR[GHCR image] -. manual deploy .-> K8s[Minikube]
  K8s --> Prom[Prometheus] --> Graf[Grafana]
```

## What is included

- **Docker:** containerized app
- **Kubernetes:** probes, secrets, self-healing, rollback
- **CI/CD:** GitHub Actions (test and publish) and a Jenkins pipeline (build and test)
- **Monitoring:** Prometheus metrics, Grafana dashboard, alert rules
- **Terraform:** creates a Kubernetes namespace (learning example)

## SLO

95% of `/ask` requests are answered within 2.5 seconds. Alerts: `SlowResponses` and `AppDown`.

## Run on Minikube

```bash
kubectl create secret generic llm-secret --from-literal=ANTHROPIC_API_KEY=dummy-key
kubectl apply -f deployment.yaml -f prometheus.yaml -f grafana.yaml
kubectl port-forward deployment/grafana 3000:3000
```

## Dashboard

![Grafana dashboard](docs/grafana.png)
