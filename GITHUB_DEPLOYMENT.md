# GitHub Deployment Guide for Trust Vault

This guide will help you deploy your Trust Vault chat application to GitHub with automated CI/CD.

## Prerequisites

- Git installed on your system
- GitHub account
- Python 3.11+ installed
- Basic knowledge of command line

## Step 1: Create GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Fill in the repository details:
   - **Repository name**: `trustvault-reputation-chat`
   - **Description**: `Anonymous chat application with reputation engine and AI content moderation`
   - **Visibility**: Choose Public or Private
   - **Initialize with**: Don't check any boxes (we'll push existing code)
5. Click "Create repository"

## Step 2: Initialize Git Repository

Open your terminal/command prompt in your project directory and run:

```bash
# Initialize git repository
git init

# Add all files to git
git add .

# Make initial commit
git commit -m "Initial commit: Trust Vault chat application with AI moderation"

# Rename branch to main (GitHub standard)
git branch -M main

# Add GitHub remote (replace with your actual repository URL)
git remote add origin https://github.com/yourusername/trustvault-reputation-chat.git

# Push to GitHub
git push -u origin main
```

## Step 3: Verify GitHub Actions

1. Go to your GitHub repository
2. Click on the "Actions" tab
3. You should see the "Django CI/CD" workflow running
4. Wait for all checks to pass (green checkmarks)

## Step 4: Configure Repository Settings

### Enable GitHub Actions

1. Go to repository Settings → Actions → General
2. Ensure "Allow all actions and reusable workflows" is selected
3. Click "Save"

### Set up Branch Protection (Optional but Recommended)

1. Go to Settings → Branches
2. Click "Add rule"
3. Enter "main" as branch name pattern
4. Check "Require a pull request before merging"
5. Check "Require status checks to pass before merging"
6. Check "Require branches to be up to date before merging"
7. Click "Create"

## Step 5: Environment Variables (For Production)

If you plan to deploy to production platforms, set up environment variables:

1. Go to Settings → Secrets and variables → Actions
2. Add the following repository secrets:
   - `SECRET_KEY`: Your Django secret key
   - `DATABASE_URL`: Your production database URL
   - `REDIS_URL`: Your Redis URL
   - `DEBUG`: Set to "False" for production

## Step 6: Test the Deployment

### Local Testing

```bash
# Test the application locally
cd backend
python manage.py runserver

# Test with Docker
docker-compose up --build
```

### GitHub Actions Testing

1. Make a small change to your code
2. Commit and push:
   ```bash
   git add .
   git commit -m "Test GitHub Actions"
   git push
   ```
3. Check the Actions tab to see the workflow running

## Step 7: Production Deployment Options

### Option 1: Heroku

1. Create a Heroku account
2. Install Heroku CLI
3. Connect your GitHub repository to Heroku
4. Set environment variables in Heroku dashboard
5. Deploy automatically from GitHub

### Option 2: Railway

1. Go to [Railway.app](https://railway.app)
2. Connect your GitHub repository
3. Set environment variables
4. Deploy automatically

### Option 3: DigitalOcean App Platform

1. Go to DigitalOcean App Platform
2. Connect your GitHub repository
3. Configure build settings
4. Set environment variables
5. Deploy

### Option 4: AWS/GCP/Azure

Use the provided Docker configuration:
```bash
# Build Docker image
docker build -t trustvault .

# Run on your cloud platform
docker run -p 8000:8000 -e SECRET_KEY=your-key trustvault
```

## Troubleshooting

### Common Issues

1. **GitHub Actions Fail**
   - Check the Actions tab for error details
   - Ensure all dependencies are in requirements.txt
   - Verify Python version compatibility

2. **Docker Build Fails**
   - Check Dockerfile syntax
   - Ensure all files are in the correct locations
   - Verify requirements.txt exists

3. **Database Connection Issues**
   - Check environment variables
   - Verify database URL format
   - Test database connectivity

4. **Static Files Not Loading**
   - Run `python manage.py collectstatic`
   - Check nginx configuration
   - Verify static files path

### Getting Help

1. Check the Actions tab for detailed error logs
2. Review the README.md for setup instructions
3. Check the DEPLOYMENT_GUIDE.md for detailed deployment info
4. Open an issue on GitHub for bugs or questions

## Security Checklist

Before deploying to production:

- [ ] Change default SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Configure proper database
- [ ] Set up SSL/HTTPS
- [ ] Configure proper ALLOWED_HOSTS
- [ ] Set up monitoring and logging
- [ ] Configure backup strategy
- [ ] Test security features

## Next Steps

After successful GitHub deployment:

1. **Set up monitoring**: Configure Sentry or similar for error tracking
2. **Add tests**: Expand test coverage for better CI/CD
3. **Performance optimization**: Implement caching and CDN
4. **Security audit**: Regular security scans and updates
5. **Documentation**: Keep README and deployment guides updated

## Support

For issues or questions:
- Open an issue on GitHub
- Check the Actions tab for CI/CD status
- Review the logs for error details
- Consult the Django documentation

---

**Happy Deploying! 🚀**

Your Trust Vault application is now ready for production deployment with automated CI/CD, security scanning, and comprehensive testing. 