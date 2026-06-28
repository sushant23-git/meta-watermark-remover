# Deployment Guide

## Cloud Deployment Options

### AWS Deployment

#### Prerequisites
- AWS Account with appropriate IAM permissions
- AWS CLI configured
- kubectl configured for EKS

#### Steps

1. **Create EKS Cluster**
   ```bash
   eksctl create cluster --name meta-watermark-remover \
     --region us-east-1 \
     --nodegroup-name gpu-workers \
     --node-type g4dn.xlarge \
     --nodes 2
   ```

2. **Create RDS PostgreSQL**
   ```bash
   aws rds create-db-instance \
     --db-instance-identifier mwr-db \
     --db-instance-class db.r6g.xlarge \
     --engine postgres \
     --master-username admin \
     --allocated-storage 100
   ```

3. **Create S3 Bucket**
   ```bash
   aws s3 mb s3://meta-watermark-remover-videos \
     --region us-east-1
   ```

4. **Deploy Application**
   ```bash
   kubectl apply -f k8s/ -n mwr
   ```

### Azure Deployment

#### Prerequisites
- Azure Account
- Azure CLI configured
- kubectl configured for AKS

#### Steps

1. **Create AKS Cluster**
   ```bash
   az aks create --resource-group mwr-rg \
     --name mwr-aks \
     --node-count 2 \
     --vm-set-type VirtualMachineScaleSets \
     --enable-managed-identity
   ```

2. **Deploy to AKS**
   ```bash
   kubectl apply -f k8s/ -n mwr
   ```

### Google Cloud Deployment

#### Prerequisites
- Google Cloud Account
- gcloud CLI configured
- kubectl configured for GKE

#### Steps

1. **Create GKE Cluster**
   ```bash
   gcloud container clusters create meta-watermark-remover \
     --zone us-central1-a \
     --num-nodes 2 \
     --machine-type n1-standard-4 \
     --accelerator type=nvidia-tesla-t4,count=1
   ```

2. **Deploy Application**
   ```bash
   kubectl apply -f k8s/ -n mwr
   ```

## CI/CD Pipeline

See `.github/workflows/` for automated testing and deployment.

### GitHub Actions

1. **CI Pipeline** (`ci.yml`)
   - Run tests
   - Lint code
   - Build Docker images

2. **Deploy Pipeline** (`deploy.yml`)
   - Push images to registry
   - Deploy to Kubernetes
   - Run integration tests

## Monitoring & Logging

### Prometheus Scrape Targets
- Backend `/metrics`
- Celery workers
- PostgreSQL
- Redis

### Grafana Dashboards
- Application Performance
- GPU Utilization
- Job Processing Metrics
- System Health

### ELK Stack Setup

```bash
helm repo add elastic https://helm.elastic.co
helm install elasticsearch elastic/elasticsearch -n mwr
helm install kibana elastic/kibana -n mwr
helm install logstash elastic/logstash -n mwr
```
