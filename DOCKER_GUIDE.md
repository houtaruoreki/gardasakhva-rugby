# Docker Deployment Guide

This guide will help you run the გარდასახვა Rugby Club website using Docker.

## Prerequisites

- Docker installed ([Download Docker Desktop](https://www.docker.com/products/docker-desktop))
- Docker Compose (included with Docker Desktop)

## Quick Start - Development

Run the entire application with a single command:

```bash
docker-compose up --build
```

The website will be available at: http://localhost:8000

To stop the containers:
```bash
docker-compose down
```

## Create Superuser

To access the admin panel, create a superuser:

```bash
docker-compose exec web python manage.py createsuperuser
```

Then visit http://localhost:8000/admin

## Production Deployment

For production with PostgreSQL and Nginx:

```bash
docker-compose -f docker-compose.prod.yml up --build -d
```

The website will be available at: http://localhost

**Important:** Before deploying to production:
1. Change `SECRET_KEY` in docker-compose.prod.yml
2. Change PostgreSQL password in docker-compose.prod.yml
3. Update `ALLOWED_HOSTS` with your domain
4. Set `DEBUG=False`

## Useful Docker Commands

### View logs
```bash
docker-compose logs -f web
```

### Run migrations
```bash
docker-compose exec web python manage.py migrate
```

### Collect static files
```bash
docker-compose exec web python manage.py collectstatic --noinput
```

### Access Django shell
```bash
docker-compose exec web python manage.py shell
```

### Rebuild containers
```bash
docker-compose down
docker-compose up --build
```

### Clean up everything (including volumes)
```bash
docker-compose down -v
```

## Environment Variables

You can create a `.env` file in the project root:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

## Deploying to Cloud with Docker

### Railway
1. Connect your GitHub repository
2. Railway will auto-detect the Dockerfile
3. Set environment variables in Railway dashboard

### Render
1. Create a new Web Service
2. Connect your GitHub repository
3. Select "Docker" as environment
4. Set environment variables in Render dashboard

### DigitalOcean App Platform
1. Create a new App
2. Connect your GitHub repository
3. Choose Dockerfile deployment
4. Configure environment variables

### AWS ECS / Azure Container Instances / Google Cloud Run
These platforms all support Docker containers directly. Push your image to their container registries and deploy.

## Benefits of Docker

✅ **Consistent Environment**: Works the same on all machines
✅ **Easy Setup**: No need to install Python, dependencies, etc.
✅ **Isolated**: Doesn't interfere with other projects
✅ **Scalable**: Easy to add more containers
✅ **Production-Ready**: Same container works in development and production
✅ **Database Included**: PostgreSQL included in production setup

## Troubleshooting

### Port already in use
If port 8000 is already in use, change it in docker-compose.yml:
```yaml
ports:
  - "8080:8000"  # Change 8000 to 8080
```

### Permission errors
On Linux/Mac, you might need to run with sudo:
```bash
sudo docker-compose up
```

### Database connection errors
Make sure the PostgreSQL container is running:
```bash
docker-compose ps
```

## File Structure

- `Dockerfile` - Main Docker configuration
- `docker-compose.yml` - Development setup
- `docker-compose.prod.yml` - Production setup with PostgreSQL and Nginx
- `nginx.conf` - Nginx configuration for production
- `.dockerignore` - Files to exclude from Docker build

## Next Steps

After running with Docker:
1. Create a superuser: `docker-compose exec web python manage.py createsuperuser`
2. Access admin at http://localhost:8000/admin
3. Add team data, matches, news, etc.
4. Deploy to your preferred cloud platform!
