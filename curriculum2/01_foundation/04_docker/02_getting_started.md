# Getting Started with Docker

## Prerequisites
- Windows 10/11, macOS, or Linux
- 4GB+ RAM (8GB recommended)
- Virtualization enabled in BIOS

## Installation
1. Download Docker Desktop from [docker.com](https://docker.com)
2. Install and start Docker Desktop
3. Verify installation:
```bash
docker --version
docker run hello-world
```

## Core Concepts
- **Docker Engine**: Container runtime
- **Images**: Read-only templates 
- **Containers**: Running image instances
- **Dockerfile**: Build instructions
- **Registry**: Image storage (Docker Hub)

## Essential Commands

### Image Management
```bash
docker images                # List images
docker pull nginx            # Download image
docker rmi <image_name>      # Remove image
docker build -t myapp .      # Build from Dockerfile
```

### Container Operations
```bash
docker run -d -p 8080:80 nginx    # Run container (detached)
docker run -it ubuntu bash        # Run interactively
docker ps                         # List running containers
docker stop <container_id>        # Stop container
docker exec -it <container_id> bash # Execute in container
docker logs <container_id>        # View logs
docker cp file.txt <container_id>:/path/ # Copy files
```

### System Management
```bash
docker system df        # Check disk usage
docker system prune     # Clean unused resources
```

## Quick Start Example
```bash
# Pull and run nginx web server
docker pull nginx
docker run -d -p 8080:80 nginx
# Visit http://localhost:8080
```

## Learn More
- **Official Documentation**: [Docker Docs](https://docs.docker.com/get-started/)
- **Interactive Tutorial**: [Docker Labs](https://labs.play-with-docker.com/)

## Fun Facts
- 🐳 Docker's whale mascot is named "Moby Dock" after Moby Dick
- 🚀 Docker was first released in 2013 and originally built on Linux containers (LXC)
- 📈 Docker Hub serves over 100 billion container image downloads annually