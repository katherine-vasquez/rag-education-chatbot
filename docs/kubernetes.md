# Kubernetes

The `k8s` folder has a basic Deployment and Service for a local cluster.

```bash
docker build -t education-chatbot:latest ./chatbot-service
kubectl apply -f k8s/
kubectl port-forward service/education-chatbot 8080:80
```

The image must be available to the cluster. With minikube, run `minikube image load education-chatbot:latest` first.
