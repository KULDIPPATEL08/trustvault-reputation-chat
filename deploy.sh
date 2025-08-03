#!/bin/bash

# Trust Vault - GitHub Deployment Script
# This script automates the deployment process to GitHub

set -e  # Exit on any error

echo "🚀 Starting Trust Vault GitHub Deployment..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if git is installed
if ! command -v git &> /dev/null; then
    print_error "Git is not installed. Please install Git first."
    exit 1
fi

# Check if we're in a git repository
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    print_status "Initializing Git repository..."
    git init
fi

# Check if GitHub remote exists
if ! git remote get-url origin &> /dev/null; then
    print_warning "No GitHub remote found. Please add your GitHub repository URL."
    echo "Example: git remote add origin https://github.com/yourusername/trustvault-reputation-chat.git"
    echo "Then run this script again."
    exit 1
fi

# Check for uncommitted changes
if ! git diff-index --quiet HEAD --; then
    print_warning "You have uncommitted changes. Please commit them first:"
    echo "git add ."
    echo "git commit -m 'Your commit message'"
    exit 1
fi

# Security checks
print_status "Running security checks..."

# Check for sensitive files
SENSITIVE_FILES=(
    ".env"
    "backend/.env"
    "backend/db.sqlite3"
    "backend/local_settings.py"
)

for file in "${SENSITIVE_FILES[@]}"; do
    if [ -f "$file" ]; then
        print_warning "Found sensitive file: $file"
        echo "This file should be in .gitignore and not committed to GitHub."
    fi
done

# Check for hardcoded secrets
if grep -r "SECRET_KEY" backend/ --include="*.py" | grep -v "os.environ" | grep -v "get_random_secret_key"; then
    print_warning "Found potential hardcoded SECRET_KEY in Python files."
fi

# Check for database credentials
if grep -r "password\|PASSWORD" backend/ --include="*.py" | grep -v "os.environ"; then
    print_warning "Found potential hardcoded database credentials."
fi

print_status "Security checks completed."

# Check if we're on main/master branch
CURRENT_BRANCH=$(git branch --show-current)
if [[ "$CURRENT_BRANCH" != "main" && "$CURRENT_BRANCH" != "master" ]]; then
    print_warning "You're not on the main branch. Current branch: $CURRENT_BRANCH"
    read -p "Do you want to continue? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Pull latest changes
print_status "Pulling latest changes from remote..."
git pull origin $CURRENT_BRANCH

# Run Django checks
print_status "Running Django deployment checks..."
cd backend
python manage.py check --deploy
python manage.py makemigrations --check --dry-run
cd ..

# Test the application
print_status "Running tests..."
cd backend
python manage.py test
cd ..

print_status "All checks passed! 🎉"

# Push to GitHub
print_status "Pushing to GitHub..."
git push origin $CURRENT_BRANCH

print_status "✅ Deployment completed successfully!"
print_status "Your Trust Vault application is now deployed to GitHub."
print_status "GitHub Actions will automatically run tests and security checks."

echo ""
echo "📋 Next steps:"
echo "1. Check GitHub Actions tab for CI/CD status"
echo "2. Set up environment variables in your deployment platform"
echo "3. Configure your production database"
echo "4. Set up SSL certificates for production"
echo ""
echo "🔗 Useful links:"
echo "- GitHub Actions: https://github.com/yourusername/trustvault-reputation-chat/actions"
echo "- Repository: https://github.com/yourusername/trustvault-reputation-chat"
echo ""
echo "📚 Documentation:"
echo "- README.md for setup instructions"
echo "- DEPLOYMENT_GUIDE.md for detailed deployment guide" 