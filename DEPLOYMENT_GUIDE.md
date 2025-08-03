# 🚀 TrustVault Chat Application - Live Deployment Guide

This guide will help you deploy the TrustVault chat application to a production environment.

## 📋 Prerequisites

- Python 3.8+ installed
- Domain name (optional but recommended)
- Server/VPS with Ubuntu 20.04+ or similar
- Basic knowledge of Linux commands

## 🎯 Quick Start (Local Testing)

### 1. Setup Production Environment

```bash
# Navigate to backend directory
cd backend

# Run the deployment script
python deploy.py
```

### 2. Test Locally

```bash
# Start the production server
gunicorn trustvault.wsgi:application --bind 0.0.0.0:8000
```

Visit: `http://localhost:8000`

## 🌐 Production Deployment Options

### Option 1: Traditional Server Deployment

#### Step 1: Server Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install required packages
sudo apt install python3 python3-pip python3-venv nginx certbot python3-certbot-nginx -y

# Create project directory
sudo mkdir -p /var/www/trustvault
sudo chown $USER:$USER /var/www/trustvault
```

#### Step 2: Deploy Application

```bash
# Clone/copy your project to server
cd /var/www/trustvault

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements_production.txt

# Setup environment
python deploy.py

# Configure environment variables
nano .env
```

Update `.env` file:
```env
DEBUG=False
SECRET_KEY=your-super-secret-key-here
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
```

#### Step 3: Configure Nginx

```bash
# Copy nginx configuration
sudo cp nginx.conf /etc/nginx/sites-available/trustvault

# Enable site
sudo ln -s /etc/nginx/sites-available/trustvault /etc/nginx/sites-enabled/

# Test nginx configuration
sudo nginx -t

# Restart nginx
sudo systemctl restart nginx
```

#### Step 4: Setup SSL Certificate

```bash
# Get SSL certificate
sudo certbot --nginx -d your-domain.com -d www.your-domain.com

# Test auto-renewal
sudo certbot renew --dry-run
```

#### Step 5: Setup Systemd Service

```bash
# Copy service file
sudo cp trustvault.service /etc/systemd/system/

# Update paths in service file
sudo nano /etc/systemd/system/trustvault.service

# Enable and start service
sudo systemctl enable trustvault
sudo systemctl start trustvault
sudo systemctl status trustvault
```

### Option 2: Docker Deployment

#### Step 1: Install Docker

```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

#### Step 2: Deploy with Docker

```bash
# Navigate to project directory
cd backend

# Build and start containers
docker-compose up -d

# Check logs
docker-compose logs -f
```

### Option 3: Cloud Platform Deployment

#### Heroku Deployment

1. **Create Heroku App:**
```bash
# Install Heroku CLI
curl https://cli-assets.heroku.com/install.sh | sh

# Login to Heroku
heroku login

# Create app
heroku create your-trustvault-app

# Add PostgreSQL (optional)
heroku addons:create heroku-postgresql:mini
```

2. **Deploy:**
```bash
# Add Heroku remote
heroku git:remote -a your-trustvault-app

# Deploy
git push heroku main

# Run migrations
heroku run python manage.py migrate

# Create superuser
heroku run python manage.py createsuperuser
```

#### Railway Deployment

1. **Connect Repository:**
   - Go to [Railway.app](https://railway.app)
   - Connect your GitHub repository
   - Add environment variables

2. **Environment Variables:**
```env
DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=your-app.railway.app
```

#### Render Deployment

1. **Create Service:**
   - Go to [Render.com](https://render.com)
   - Create new Web Service
   - Connect your repository

2. **Build Command:**
```bash
pip install -r requirements_production.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

3. **Start Command:**
```bash
gunicorn trustvault.wsgi:application
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `DEBUG` | Debug mode | `False` |
| `SECRET_KEY` | Django secret key | `your-secret-key` |
| `ALLOWED_HOSTS` | Allowed domains | `your-domain.com,www.your-domain.com` |

### Database Configuration

For production, consider using PostgreSQL:

```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': os.environ.get('DB_PORT', '5432'),
    }
}
```

### Static Files

```bash
# Collect static files
python manage.py collectstatic --noinput

# Serve with nginx or CDN
```

## 🔒 Security Checklist

- [ ] Change default `SECRET_KEY`
- [ ] Set `DEBUG=False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Enable HTTPS/SSL
- [ ] Set secure headers
- [ ] Use strong passwords
- [ ] Regular security updates
- [ ] Database backups
- [ ] Monitor logs

## 📊 Monitoring

### Logs

```bash
# View application logs
tail -f logs/django.log

# View nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log

# View systemd logs
sudo journalctl -u trustvault -f
```

### Health Check

Create a health check endpoint:

```python
# views.py
from django.http import JsonResponse

def health_check(request):
    return JsonResponse({'status': 'healthy'})
```

## 🚀 Performance Optimization

### 1. Database Optimization

```python
# settings.py
DATABASES = {
    'default': {
        # ... existing config
        'OPTIONS': {
            'CONN_MAX_AGE': 60,
        }
    }
}
```

### 2. Caching

```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### 3. Static Files CDN

Use a CDN like Cloudflare or AWS CloudFront for static files.

## 🔄 Updates and Maintenance

### Update Application

```bash
# Pull latest changes
git pull origin main

# Install new dependencies
pip install -r requirements_production.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Restart service
sudo systemctl restart trustvault
```

### Backup Database

```bash
# Create backup
python manage.py dumpdata > backup.json

# Restore backup
python manage.py loaddata backup.json
```

## 🆘 Troubleshooting

### Common Issues

1. **500 Error:**
   - Check logs: `tail -f logs/django.log`
   - Verify environment variables
   - Check file permissions

2. **Static Files Not Loading:**
   - Run: `python manage.py collectstatic`
   - Check nginx configuration
   - Verify static files directory

3. **Database Errors:**
   - Run migrations: `python manage.py migrate`
   - Check database connection
   - Verify database permissions

4. **SSL Issues:**
   - Check certificate validity
   - Verify nginx SSL configuration
   - Test with: `curl -I https://your-domain.com`

### Support

- Check Django documentation: https://docs.djangoproject.com/
- Review nginx documentation: https://nginx.org/en/docs/
- Monitor application logs for errors

## 🎉 Success!

Your TrustVault chat application is now live! Users can:

- ✅ Create accounts and join rooms
- ✅ Send messages with AI moderation
- ✅ Share rooms via multiple methods
- ✅ Use dark/light mode
- ✅ Access from any device

**Live URL:** `https://your-domain.com`

---

*For additional support or questions, refer to the Django documentation or contact your system administrator.* 