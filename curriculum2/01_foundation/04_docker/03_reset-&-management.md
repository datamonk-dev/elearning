# Docker Container Management & Cleanup

## Container States
- **Created** → Container exists but not started
- **Running** → Actively executing  
- **Paused** → Processes suspended
- **Stopped** → Container exited
- **Removed** → Container deleted

## Essential Commands

### Single Container Operations
```bash
# Stop container
docker stop <container_id>

# Force stop
docker kill <container_id>

# Remove container
docker rm <container_id>

# Stop & remove
docker rm -f <container_id>
```

### Bulk Operations
```bash
# Stop all containers
docker stop $(docker ps -q)

# Remove all stopped containers
docker container prune

# Remove all containers
docker rm -f $(docker ps -aq)
```

## System Cleanup Levels

### 1. Light Cleanup (Daily Use)
```bash
docker system prune
```

### 2. Deep Cleanup
```bash
docker system prune -a
```

### 3. Nuclear Reset (Everything!)
```bash
docker system prune -a --volumes
```

### Selective Cleanup
```bash
docker image prune    # Remove dangling images
docker volume prune   # Remove unused volumes
docker network prune  # Remove unused networks
```

## Monitoring & Troubleshooting

```bash
docker stats          # Resource usage
docker system df      # Disk usage
docker system info    # System details
docker inspect <id>   # Container details
```

## Best Practices
- Use `docker-compose down -v` for complete cleanup
- Tag images with versions
- Use `.dockerignore` files
- Regular cleanup prevents issues

## Learn More
- [Official Docker Documentation](https://docs.docker.com/engine/reference/commandline/docker/)
- [Docker Best Practices Guide](https://docs.docker.com/develop/dev-best-practices/)

## Fun Facts 🐳
- **Docker's whale logo** represents containers floating on the ocean, with each container being a shipping container on the whale's back
- **The name "Docker"** comes from dock workers who load and unload shipping containers - just like how Docker loads and unloads application containers!