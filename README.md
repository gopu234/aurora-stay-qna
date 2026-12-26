# aurora-stay-qna

Aurora RAG deployment guide for GitHub Codespaces.

> **⚠️ Important:** Delete the Codespace after using it to avoid incurring extra charges.

---

## Initial Setup & Build

Build the Docker images for both the backend and frontend services:

```bash
# Build backend image
cd backend
docker build -t aurora-backend .

# Build frontend image
cd ../frontend
docker build -t aurora-frontend .
```

---

## Running & Updating the Services

When new changes are pushed to the repository, pull the latest code, rebuild the images, and restart the containers.

### 1. Pull Latest Changes

```bash
git pull origin main
```

### 2. Backend Service

```bash
# Rebuild image (if any backend files changed)
cd backend && docker build -t aurora-backend .

# Restart container
docker rm -f backend
docker run --name backend --network host \
  -e OPENAI_API_KEY="\$OPENAI_API_KEY" \
  -e OPENAI_API_BASE="\$OPENAI_API_BASE" \
  aurora-backend
```

### 3. Frontend Service

```bash
# Rebuild image (if any frontend files changed)
cd frontend && docker build -t aurora-frontend .

# Restart container
docker rm -f frontend
docker run --name frontend --network host aurora-frontend
```
