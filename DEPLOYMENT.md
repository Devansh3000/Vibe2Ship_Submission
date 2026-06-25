# Deployment Guide - Last-Minute Life Saver

This guide provides detailed instructions for deploying the Last-Minute Life Saver application to Google Cloud Platform using Cloud Run.

## Prerequisites

### Required Accounts and Tools
1. **Google Cloud Platform Account**
   - Create at [cloud.google.com](https://cloud.google.com)
   - Enable billing for your project

2. **Google Gemini API Key**
   - Obtain from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Keep this key secure

3. **GitHub Account**
   - For CI/CD automation
   - Repository should be created

4. **Local Tools**
   - Google Cloud SDK (`gcloud` CLI)
   - Docker Desktop
   - Git

## GCP Project Setup

### Step 1: Create GCP Project

```bash
# Set your project ID
export PROJECT_ID="last-minute-life-saver"

# Create project
gcloud projects create $PROJECT_ID --name="Last-Minute Life Saver"

# Set as active project
gcloud config set project $PROJECT_ID

# Enable billing (required for Cloud Run)
# Do this through the GCP Console: https://console.cloud.google.com/billing
```

### Step 2: Enable Required APIs

```bash
# Enable Cloud Run API
gcloud services enable run.googleapis.com

# Enable Container Registry API
gcloud services enable containerregistry.googleapis.com

# Enable Cloud Build API (for CI/CD)
gcloud services enable cloudbuild.googleapis.com
```

### Step 3: Create Service Account

```bash
# Create service account
gcloud iam service-accounts create cloud-run-deployer \
    --display-name="Cloud Run Deployer"

# Grant necessary permissions
gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:cloud-run-deployer@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/run.admin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:cloud-run-deployer@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/storage.admin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
    --member="serviceAccount:cloud-run-deployer@$PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/iam.serviceAccountUser"

# Create and download key
gcloud iam service-accounts keys create key.json \
    --iam-account=cloud-run-deployer@$PROJECT_ID.iam.gserviceaccount.com

# IMPORTANT: Keep key.json secure and never commit to git
```

## GitHub Setup

### Step 1: Create Repository Secrets

Go to your GitHub repository settings → Secrets and variables → Actions

Add the following secrets:

1. **GCP_PROJECT_ID**
   ```
   Value: your-project-id
   ```

2. **GCP_SA_KEY**
   ```
   Value: <entire contents of key.json file>
   ```

3. **GEMINI_API_KEY**
   ```
   Value: your_gemini_api_key
   ```

4. **FRONTEND_URL** (optional)
   ```
   Value: https://your-cloud-run-url.run.app
   ```

### Step 2: Push Code to GitHub

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Last-Minute Life Saver"

# Add remote
git remote add origin https://github.com/yourusername/last-minute-life-saver.git

# Push to main branch
git push -u origin main
```

The GitHub Actions workflow will automatically:
1. Build Docker image
2. Push to Google Container Registry
3. Deploy to Cloud Run
4. Output the service URL

## Manual Deployment

If you prefer to deploy manually without CI/CD:

### Step 1: Build Docker Image

```bash
# Build the image
docker build -t gcr.io/$PROJECT_ID/last-minute-life-saver:latest .

# Test locally (optional)
docker run -p 8000:8000 \
  -e GEMINI_API_KEY=your_api_key \
  gcr.io/$PROJECT_ID/last-minute-life-saver:latest
```

### Step 2: Push to Container Registry

```bash
# Authenticate Docker with GCR
gcloud auth configure-docker

# Push image
docker push gcr.io/$PROJECT_ID/last-minute-life-saver:latest
```

### Step 3: Deploy to Cloud Run

```bash
# Deploy
gcloud run deploy last-minute-life-saver \
  --image gcr.io/$PROJECT_ID/last-minute-life-saver:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 8000 \
  --memory 2Gi \
  --cpu 1 \
  --timeout 300 \
  --max-instances 10 \
  --set-env-vars "GEMINI_API_KEY=your_gemini_api_key"

# Get service URL
gcloud run services describe last-minute-life-saver \
  --platform managed \
  --region us-central1 \
  --format 'value(status.url)'
```

## Post-Deployment

### Verify Deployment

1. **Health Check**
   ```bash
   curl https://your-service-url.run.app/
   ```

2. **API Documentation**
   - Visit: `https://your-service-url.run.app/docs`

3. **Frontend Access**
   - Visit: `https://your-service-url.run.app`

### Update Environment Variables

To update environment variables after deployment:

```bash
gcloud run services update last-minute-life-saver \
  --platform managed \
  --region us-central1 \
  --set-env-vars "GEMINI_API_KEY=new_key,ANOTHER_VAR=value"
```

### View Logs

```bash
# Stream logs
gcloud run services logs tail last-minute-life-saver \
  --platform managed \
  --region us-central1

# View specific logs
gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=last-minute-life-saver" \
  --limit 50 \
  --format json
```

## Scaling Configuration

### Adjust Resources

```bash
# Update memory and CPU
gcloud run services update last-minute-life-saver \
  --memory 4Gi \
  --cpu 2 \
  --platform managed \
  --region us-central1

# Update concurrency and instances
gcloud run services update last-minute-life-saver \
  --concurrency 100 \
  --min-instances 1 \
  --max-instances 20 \
  --platform managed \
  --region us-central1
```

### Cost Optimization

For a hackathon/prototype:
- **Memory**: 2Gi (sufficient for most workloads)
- **CPU**: 1 (can scale to 2 for production)
- **Min instances**: 0 (to reduce costs when idle)
- **Max instances**: 10 (adjust based on expected load)

## Custom Domain Setup

### Step 1: Domain Mapping

```bash
# Map custom domain
gcloud run domain-mappings create \
  --service last-minute-life-saver \
  --domain your-domain.com \
  --platform managed \
  --region us-central1
```

### Step 2: Update DNS

Follow the instructions from the previous command to add DNS records.

## Monitoring

### Cloud Console Monitoring

1. Go to [Cloud Run Console](https://console.cloud.google.com/run)
2. Select your service
3. View metrics:
   - Request count
   - Request latency
   - Memory utilization
   - CPU utilization
   - Error rate

### Set Up Alerts

```bash
# Create alert for high error rate
gcloud alpha monitoring policies create \
  --notification-channels=CHANNEL_ID \
  --display-name="High Error Rate" \
  --condition-display-name="Error rate > 5%" \
  --condition-threshold-value=0.05 \
  --condition-threshold-duration=60s
```

## Troubleshooting

### Common Issues

**1. Deployment Fails**
- Check service account permissions
- Verify all required APIs are enabled
- Review build logs in Cloud Build

**2. Service Not Accessible**
- Ensure `--allow-unauthenticated` flag was used
- Check firewall rules
- Verify region is correct

**3. High Latency**
- Increase memory/CPU allocation
- Enable minimum instances to reduce cold starts
- Review application logs for bottlenecks

**4. Out of Memory Errors**
- Increase memory allocation
- Check for memory leaks in application
- Monitor memory usage in Cloud Console

### Debug Commands

```bash
# Get service details
gcloud run services describe last-minute-life-saver \
  --platform managed \
  --region us-central1

# List revisions
gcloud run revisions list \
  --service last-minute-life-saver \
  --platform managed \
  --region us-central1

# Rollback to previous revision
gcloud run services update-traffic last-minute-life-saver \
  --to-revisions REVISION_NAME=100 \
  --platform managed \
  --region us-central1
```

## Security Best Practices

1. **Never commit secrets**
   - Use GitHub Secrets for CI/CD
   - Use Secret Manager for production

2. **Use Secret Manager** (Production)
   ```bash
   # Create secret
   echo -n "your_api_key" | gcloud secrets create gemini-api-key --data-file=-
   
   # Grant service access
   gcloud secrets add-iam-policy-binding gemini-api-key \
     --member="serviceAccount:SERVICE_ACCOUNT@PROJECT.iam.gserviceaccount.com" \
     --role="roles/secretmanager.secretAccessor"
   ```

3. **Enable VPC Connector** (Optional, for private resources)
4. **Use Cloud Armor** (For DDoS protection)
5. **Enable Cloud Audit Logs**

## Cost Estimation

Approximate monthly costs for moderate usage:

- **Cloud Run**: ~$10-30/month (with min instances = 0)
- **Container Registry**: ~$0.10/GB/month
- **Cloud Build**: Free tier sufficient for hackathon
- **Gemini API**: Check current pricing at ai.google.dev

## Cleanup

To avoid charges, delete resources when no longer needed:

```bash
# Delete Cloud Run service
gcloud run services delete last-minute-life-saver \
  --platform managed \
  --region us-central1

# Delete container images
gcloud container images delete gcr.io/$PROJECT_ID/last-minute-life-saver:latest

# Delete project (removes everything)
gcloud projects delete $PROJECT_ID
```

## Support

For deployment issues:
- Check [Cloud Run Documentation](https://cloud.google.com/run/docs)
- Review [GitHub Actions Logs](https://github.com/yourusername/repo/actions)
- Open an issue in the repository

---

**Last Updated**: 2024
**Maintainer**: Vibe2Ship Hackathon Team
