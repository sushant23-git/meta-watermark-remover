# Setup Guide

## Prerequisites

- Docker & Docker Compose
- Python 3.10+
- Node.js 18+
- CUDA 11.8+ (for GPU support)
- Git

## Development Environment

### 1. Clone Repository

```bash
git clone https://github.com/sushant23-git/meta-watermark-remover.git
cd meta-watermark-remover
```

### 2. Create Environment File

```bash
cp .env.example .env
```

Edit `.env` with your settings:
- Database credentials
- S3 configuration
- API keys
- GPU settings

### 3. Start Services

```bash
# Build and start all services
make build
make up

# Or manually:
docker-compose up -d
```

### 4. Initialize Database

```bash
# Run migrations
make db-migrate

# Or manually:
docker-compose exec backend alembic upgrade head
```

### 5. Access Application

- Frontend: http://localhost:3000
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Flower (Task Monitor): http://localhost:5555

## Production Deployment

### Kubernetes Setup

```bash
# Create namespace
kubectl create namespace mwr

# Apply secrets
kubectl apply -f k8s/secrets.yaml -n mwr

# Deploy infrastructure
kubectl apply -f k8s/ -n mwr

# Monitor deployment
kubectl get pods -n mwr
```

### Helm Deployment

```bash
# Add Helm repository
helm add repo mwr https://repo.example.com/charts

# Install chart
helm install meta-watermark-remover mwr/meta-watermark-remover \
  -f helm/values-prod.yaml \
  -n mwr
```

### Infrastructure as Code (Terraform)

```bash
# Initialize Terraform
cd terraform
terraform init

# Plan infrastructure
terraform plan -out=tfplan

# Apply configuration
terraform apply tfplan
```

## Testing

### Backend Tests

```bash
cd backend
pytest tests/ -v --cov=app
```

### Frontend Tests

```bash
cd frontend
npm test
```

## Monitoring

### Prometheus

Access at http://localhost:9090

### Grafana

Access at http://localhost:3001
Default credentials: admin/admin

### Logs

```bash
# View service logs
docker-compose logs -f backend
docker-compose logs -f worker
```
