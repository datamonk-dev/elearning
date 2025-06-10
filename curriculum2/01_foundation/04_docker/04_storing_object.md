# Docker Storage Architecture

## Core Storage Components
- **Images** → Read-only layered templates
- **Containers** → Thin writable layer on images  
- **Volumes** → Persistent data storage
- **Bind Mounts** → Direct host filesystem access
- **tmpfs Mounts** → Memory-based temporary storage

## Image Layer System

### Layered Architecture
```dockerfile
FROM ubuntu:20.04          # Layer 1: Base OS
RUN apt-get update         # Layer 2: Updates
RUN apt-get install nginx  # Layer 3: Software
COPY index.html /var/www/  # Layer 4: Files
```

### Layer Benefits
- **Efficient Storage** → Shared layers between images
- **Fast Updates** → Only changed layers rebuild
- **Caching** → Reuses unchanged layers
- **Distribution** → Downloads only new layers

## Container Storage Structure
```
┌─────────────────────┐
│   Writable Layer    │ ← Container changes
├─────────────────────┤
│     Image Layer     │ ← Read-only
├─────────────────────┤
│     Base Layer      │ ← Read-only
└─────────────────────┘
```

**Copy-on-Write (CoW)**: Files copied to writable layer when modified, original stays intact.

## Storage Types

### 1. Volumes (Recommended)
```bash
docker volume create mydata          # Create volume
docker run -v mydata:/data nginx     # Use volume
docker volume ls                     # List volumes
docker volume inspect mydata        # Volume details
```

### 2. Bind Mounts
```bash
docker run -v /host/path:/container/path nginx  # Mount directory
docker run -v $(pwd):/app myapp                 # Mount current dir
```

### 3. tmpfs Mounts
```bash
docker run --tmpfs /tmp nginx        # Memory storage
```

## Storage Optimization

### Multi-stage Build
```dockerfile
FROM node:16 AS builder
COPY package*.json ./
RUN npm install && npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
```

### Best Practices
- **Layer Ordering** → Frequently changing layers last
- **Minimize Layers** → Combine RUN commands
- **Use .dockerignore** → Exclude unnecessary files
- **Minimal Base Images** → Alpine, distroless images
- **Clean Same Layer** → Remove temp files in same RUN

## Storage Monitoring
```bash
docker system df          # Storage usage overview
docker system df -v       # Detailed breakdown
docker ps -s              # Container sizes
docker info | grep "Storage Driver"  # Check driver
```

## Storage Drivers
- **overlay2** → Default on most Linux
- **aufs** → Legacy systems
- **devicemapper** → Red Hat/CentOS
- **btrfs/zfs** → Specific filesystems

## Learn More
- [Docker Storage Documentation](https://docs.docker.com/storage/)
- [Docker Layer Architecture Guide](https://docs.docker.com/storage/storagedriver/)

## Fun Facts 🚢
- **Docker's layered system** was inspired by Git's approach to version control - both use content-addressable storage and hash-based deduplication
- **The overlay2 driver** can handle up to 128 layers per image, but Docker recommends keeping images under 42 layers for optimal performance!