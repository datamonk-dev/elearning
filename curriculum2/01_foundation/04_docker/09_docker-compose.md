# Docker Compose Quick Reference

## Core Concepts
- **Services** → Individual containers
- **Networks** → Inter-service communication
- **Volumes** → Persistent data storage
- **Dependencies** → Service startup ordering

## Basic docker-compose.yml
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - .:/app
    environment:
      - DEBUG=1
    depends_on:
      - db

  db:
    image: postgres:13
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    volumes:
      - db_data:/var/lib/postgresql/data

volumes:
  db_data:
```

## Service Configuration

### Build & Images
```yaml
services:
  app:
    image: nginx:alpine           # Use existing image
    build: .                      # Build from Dockerfile
    build:
      context: ./app
      dockerfile: Dockerfile.dev
      args:
        - VERSION=1.0
```

### Networking & Ports
```yaml
services:
  web:
    ports:
      - "8080:80"                 # host:container
      - "127.0.0.1:8080:80"       # bind specific interface
    expose:
      - "3000"                    # internal only
    networks:
      - frontend
```

### Volumes & Environment
```yaml
services:
  app:
    volumes:
      - app_data:/data            # named volume
      - ./src:/app/src            # bind mount
      - ./config:/app/config:ro   # read-only
    environment:
      - NODE_ENV=production
    env_file:
      - .env
```

## Common Stacks

### LAMP Stack
```yaml
version: '3.8'
services:
  web:
    image: php:8.0-apache
    ports:
      - "80:80"
    volumes:
      - ./src:/var/www/html
    depends_on:
      - db

  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: rootpass
      MYSQL_DATABASE: myapp
    volumes:
      - mysql_data:/var/lib/mysql

volumes:
  mysql_data:
```

### MEAN/MERN Stack
```yaml
version: '3.8'
services:
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend

  backend:
    build: ./backend
    ports:
      - "5000:5000"
    environment:
      - MONGODB_URI=mongodb://mongo:27017/myapp
    depends_on:
      - mongo

  mongo:
    image: mongo:5.0
    volumes:
      - mongo_data:/data/db

volumes:
  mongo_data:
```

## Essential Commands

### Basic Operations
```bash
docker-compose up -d              # Start detached
docker-compose down               # Stop and remove
docker-compose restart            # Restart services
docker-compose build              # Build images
docker-compose ps                 # View services
docker-compose logs -f            # Follow logs
docker-compose exec web bash      # Execute commands
```

### Advanced Operations
```bash
docker-compose config             # Validate YAML
docker-compose pull               # Pull latest images
docker-compose up --build         # Rebuild and start
docker-compose down -v            # Remove volumes
docker-compose scale web=3        # Scale services
```

## Networks & Communication
```yaml
# Services communicate using service names
services:
  web:
    image: nginx
  api:
    image: node:alpine
    # Accesses nginx at http://web/

networks:
  frontend:
    driver: bridge
  backend:
    internal: true                # No external access
```

## Environment Configuration

### .env File
```bash
# .env
COMPOSE_PROJECT_NAME=myapp
POSTGRES_USER=admin
POSTGRES_PASSWORD=secret
NODE_ENV=development
```

### Variable Substitution
```yaml
services:
  db:
    image: postgres:${POSTGRES_VERSION:-13}
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
    ports:
      - "${DB_PORT:-5432}:5432"
```

## Multi-Environment Setup
```bash
# Override files for different environments
# Base: docker-compose.yml
# Dev: docker-compose.override.yml
# Prod: docker-compose.prod.yml

# Usage
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up
```

## Health Checks
```yaml
services:
  web:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost/health"]
      interval: 30s
      timeout: 10s
      retries: 3
  
  app:
    depends_on:
      db:
        condition: service_healthy
```

## Best Practices

### Development
- Use `.env` files for configuration
- Mount source code for live reloading
- Use override files for environments
- Implement health checks

### Production
- Pin specific image versions
- Configure resource limits
- Use external secrets
- Monitor with `docker stats`

## Troubleshooting
```bash
# Validate configuration
docker-compose config --quiet

# Debug services
docker-compose ps
docker-compose logs service_name
docker-compose exec service ping other_service

# Clean restart
docker-compose down -v && docker-compose up --build
```

## Command Cheat Sheet
```bash
# Lifecycle
docker-compose up -d              # Start services
docker-compose down               # Stop services
docker-compose restart            # Restart services

# Management
docker-compose ps                 # List services
docker-compose logs -f web        # Follow logs
docker-compose exec web bash      # Access container
docker-compose build              # Build images
docker-compose pull               # Update images
docker-compose config             # Validate YAML
```

## Learn More
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Compose File Reference](https://docs.docker.com/compose/compose-file/)

## Fun Facts 🐳
- **Docker Compose was originally called "Fig"** and was created by a startup called Orchard before Docker acquired it in 2014 and renamed it to Docker Compose
- **The YAML format** used in docker-compose.yml files was chosen because it's more human-readable than JSON, making it easier for developers to write and maintain complex multi-container applications!