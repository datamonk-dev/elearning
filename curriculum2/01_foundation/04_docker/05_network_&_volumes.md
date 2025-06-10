# Docker Networking & Volumes

## Network Types
- **Bridge** → Default isolated network
- **Host** → Direct host network access
- **None** → No networking
- **Overlay** → Multi-host networking
- **Custom** → User-defined networks

## Bridge Networks

### Default Bridge
```bash
docker run -d --name web1 nginx
docker run -d --name web2 nginx
docker network inspect bridge
```

### Custom Bridge (Recommended)
```bash
# Create custom network
docker network create mynetwork

# Run containers with name resolution
docker run -d --network mynetwork --name web1 nginx
docker run -d --network mynetwork --name web2 nginx

# Test connectivity
docker exec web1 ping web2
```

### Benefits
- **DNS Resolution** → Use container names
- **Better Isolation** → Separate from default
- **Dynamic Connection** → Runtime connect/disconnect

## Port Mapping
```bash
docker run -p 8080:80 nginx              # Specific port
docker run -P nginx                      # Random port
docker run -p 8080:80 -p 8443:443 nginx # Multiple ports
docker run -p 127.0.0.1:8080:80 nginx   # Specific interface
```

## Docker Compose Networking
```yaml
version: '3.8'
services:
  web:
    image: nginx
    ports:
      - "8080:80"
    networks:
      - frontend

  api:
    build: ./api
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/mydb
    networks:
      - backend

  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=mydb
    volumes:
      - db_data:/var/lib/postgresql/data
    networks:
      - backend

networks:
  frontend:
  backend:

volumes:
  db_data:
```

## Volume Types Comparison

| Type | Use Case | Performance | Persistence | Host Access |
|------|----------|-------------|-------------|-------------|
| **Named Volumes** | Databases | High | Yes | Limited |
| **Bind Mounts** | Development | Medium | Yes | Full |
| **tmpfs** | Temporary | Highest | No | No |

## Volume Operations
```bash
# Create and use volumes
docker volume create myvolume
docker run -v myvolume:/data nginx

# Share between containers
docker run -v shared:/data container1
docker run -v shared:/data container2

# Backup volume
docker run --rm -v myvolume:/data -v $(pwd):/backup \
    alpine tar czf /backup/backup.tar.gz -C /data .

# Restore volume
docker run --rm -v myvolume:/data -v $(pwd):/backup \
    alpine tar xzf /backup/backup.tar.gz -C /data
```

## Network Troubleshooting
```bash
# Network inspection
docker network ls
docker network inspect <network_name>

# Container connectivity
docker exec -it <container> ping <target>
docker exec -it <container> netstat -tlnp
docker exec -it <container> nslookup <hostname>

# Resource monitoring
docker stats
```

## Best Practices

### Security
- **Least Privilege** → Expose only necessary ports
- **Network Segmentation** → Use custom networks
- **Non-root Users** → Avoid root when possible

### Performance
- **Host Networking** → For high-performance apps
- **Container Placement** → Co-locate communicating services

## Microservices Pattern
```yaml
services:
  gateway:
    image: nginx
    ports:
      - "80:80"
    networks:
      - frontend

  user-service:
    image: user-api
    networks:
      - backend

  database:
    image: postgres
    networks:
      - backend
```

## Learn More
- [Docker Networking Documentation](https://docs.docker.com/network/)
- [Docker Volume Management Guide](https://docs.docker.com/storage/volumes/)

## Fun Facts 🌐
- **Docker's default bridge network** uses the 172.17.0.0/16 IP range, which was chosen because it's rarely used in corporate networks, avoiding conflicts
- **The overlay network driver** was originally developed by Docker for Docker Swarm but became so popular that Kubernetes adopted similar concepts for its own networking model!