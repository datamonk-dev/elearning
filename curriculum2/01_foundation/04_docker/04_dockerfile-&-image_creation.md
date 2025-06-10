# Dockerfile & Image Creation

## Core Instructions
- **FROM** → Base image selection
- **WORKDIR** → Set working directory
- **COPY/ADD** → Copy files to image
- **RUN** → Execute build commands
- **CMD** → Default container command
- **ENTRYPOINT** → Main command (non-overridable)
- **EXPOSE** → Document port usage
- **ENV** → Environment variables
- **ARG** → Build-time variables
- **USER** → Set user context

## Basic Dockerfile
```dockerfile
FROM node:16-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
USER node
CMD ["npm", "start"]
```

## Multi-Stage Build
```dockerfile
# Build stage
FROM node:16 AS builder
WORKDIR /app
COPY package*.json ./
RUN npm install && npm run build

# Production stage
FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Build Commands
```bash
# Basic build
docker build -t myapp:latest .

# With specific Dockerfile
docker build -f Dockerfile.prod -t myapp .

# With build arguments
docker build --build-arg VERSION=1.0 -t myapp .

# No cache
docker build --no-cache -t myapp .

# Multi-platform
docker buildx build --platform linux/amd64,linux/arm64 -t myapp .
```

## Image Management
```bash
# List images
docker images

# Remove image
docker rmi myapp:latest

# Tag image
docker tag myapp:latest myapp:v1.0

# Remove unused
docker image prune -a

# Inspect image
docker inspect myapp:latest
docker history myapp:latest
```

## Best Practices

### Optimization
- **Layer Order** → Least to most frequently changing
- **Combine Commands** → Use `&&` in RUN instructions
- **Small Base Images** → Alpine, distroless, scratch
- **Multi-stage** → Separate build and runtime
- **.dockerignore** → Exclude unnecessary files

### Efficient Structure
```dockerfile
FROM node:16-alpine                    # Base (rarely changes)
RUN apk add --no-cache curl           # System deps
WORKDIR /app
COPY package*.json ./                 # App deps
RUN npm ci --only=production
COPY . .                              # Code (changes frequently)
EXPOSE 3000
USER node
CMD ["npm", "start"]
```

## Instruction Details

### FROM
```dockerfile
FROM node:16.14.2-alpine    # Specific version (recommended)
FROM node:16 AS builder     # Multi-stage
```

### RUN
```dockerfile
# Combine commands for fewer layers
RUN apt-get update && \
    apt-get install -y curl && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*
```

### COPY vs ADD
```dockerfile
COPY package.json ./        # Simple copying (preferred)
ADD archive.tar.gz /app/    # Auto-extraction
```

### ENV vs ARG
```dockerfile
ARG NODE_VERSION=16         # Build-time only
FROM node:${NODE_VERSION}

ENV NODE_ENV=production     # Runtime available
```

### CMD vs ENTRYPOINT
```dockerfile
CMD ["npm", "start"]        # Overridable
ENTRYPOINT ["java", "-jar"] # Fixed entry point
CMD ["app.jar"]             # Default parameters
```

## Security Best Practices
```dockerfile
FROM node:16-alpine
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nextjs -u 1001
COPY --chown=nextjs:nodejs . .
USER nextjs:nodejs
```

### Security Checklist
- **Specific Versions** → Avoid `latest` tags
- **Non-root User** → Always use USER instruction
- **No Secrets** → Don't embed credentials
- **Minimal Permissions** → Use `--chown` with COPY

## Size Optimization
```dockerfile
# Alpine base
FROM node:16-alpine

# Multi-stage to remove build deps
FROM node:16-alpine AS builder
RUN npm install && npm run build
FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
```

## .dockerignore
```
node_modules/
.git/
.env
*.log
coverage/
README.md
```

## Advanced Features

### Health Checks
```dockerfile
HEALTHCHECK --interval=30s --timeout=3s \
  CMD curl -f http://localhost:3000/health || exit 1
```

### Build Arguments
```dockerfile
ARG BUILD_DATE
ARG VERSION
LABEL build_date=$BUILD_DATE version=$VERSION
```

## Quick Commands Reference
```bash
# Build & Tag
docker build -t app:v1.0 .
docker tag app:v1.0 registry.com/app:v1.0

# Registry
docker push registry.com/app:v1.0
docker pull registry.com/app:v1.0

# Inspection
docker images --format "table {{.Repository}}\t{{.Size}}"
docker system df
```

## Troubleshooting
```bash
# Debug build issues
docker build --no-cache -t myapp .
docker run -it <intermediate_id> sh

# Check layer history
docker history myapp:latest

# Size analysis
docker images | grep myapp
```

## Learn More
- [Dockerfile Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Multi-stage Build Guide](https://docs.docker.com/build/building/multi-stage/)

## Fun Facts 🐋
- **The Dockerfile format** was inspired by Unix Makefiles, which is why it uses similar UPPERCASE instruction syntax and dependency-based building
- **Docker images use content-addressable storage** - each layer is identified by a SHA256 hash of its contents, meaning identical layers are automatically deduplicated across all images on your system!