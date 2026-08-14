# 部署

## Docker

```bash
docker build -t harnesskit .
docker run -p 8000:8000 harnesskit
```

## docker-compose

```bash
docker compose up -d
```

## Kubernetes

```bash
kubectl apply -f k8s/
```

## Helm

```bash
helm install harnesskit ./helm/harnesskit
```
