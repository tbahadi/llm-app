[![CI](https://github.com/tbahadi/llm-app/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/tbahadi/llm-app/actions/workflows/ci.yml)

# llm-app

A small Flask service that simulates an LLM call (random latency and token count), containerized with Docker. Built as the base project for my SRE learning path: Docker, Kubernetes, Terraform, CI/CD, then Prometheus and SLOs.

## Run

```
docker compose up -d --build
```

## Test

```
curl http://localhost:5000/health
curl -X POST http://localhost:5000/ask -H "Content-Type: application/json" -d '{"question":"hi"}'
```

## Stop

```
docker compose down
```
