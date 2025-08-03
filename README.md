# Trust Vault – Anonymous Chat with Reputation Engine

A Django-based anonymous chat application with real-time messaging, reputation tracking, and AI-powered content moderation.

[![Django CI/CD](https://github.com/yourusername/trustvault-reputation-chat/workflows/Django%20CI%3ACD/badge.svg)](https://github.com/yourusername/trustvault-reputation-chat/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![Django 4.2](https://img.shields.io/badge/django-4.2-green.svg)](https://www.djangoproject.com/)

## Features

- 🔐 **Anonymous Chat**: Users can chat anonymously while maintaining reputation
- 🏆 **Reputation System**: Users gain/lose reputation based on message votes
- 🤖 **AI Content Moderation**: Real-time toxicity and sentiment analysis
- ⚡ **Real-time Messaging**: WebSocket-based instant messaging
- 🛡️ **Trust Indicators**: Visual reputation badges and toxicity warnings
- 📊 **Voting System**: Users can vote on messages to influence reputation

## Technology Stack

- **Backend**: Django 4.2.7 + Channels 4.0.0
- **Frontend**: Bootstrap 5 + Font Awesome
- **Real-time**: WebSocket with Django Channels
- **AI/ML**: Transformers (Hugging Face) for sentiment and toxicity analysis
- **Database**: SQLite (can be easily changed to PostgreSQL/MySQL)

## Quick Start

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- Git (for deployment)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd trustvault_reputation_chat
   ```

2. **Navigate to backend directory**
   ```bash
   cd backend
   ```

3. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

4. **Activate virtual environment**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

5. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

6. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create superuser (admin)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

9. **Access the application**
   - Main app: http://localhost:8000
   - Admin panel: http://localhost:8000/admin

## 🚀 GitHub Deployment

### Quick Deployment

1. **Create a GitHub repository**
   ```bash
   # Create a new repository on GitHub.com
   # Then initialize and push your code:
   git init
   git add .
   git commit -m "Initial commit: Trust Vault chat application"
   git branch -M main
   git remote add origin https://github.com/yourusername/trustvault-reputation-chat.git
   git push -u origin main
   ```

2. **Use the automated deployment script**
   ```bash
   # Make the script executable (if not already)
   chmod +x deploy.sh
   
   # Run the deployment script
   ./deploy.sh
   ```

3. **Manual deployment steps**
   ```bash
   # Add all files to git
   git add .
   
   # Commit changes
   git commit -m "Add deployment configuration and CI/CD"
   
   # Push to GitHub
   git push origin main
   ```

### GitHub Actions CI/CD

The project includes automated CI/CD with GitHub Actions that will:
- ✅ Run tests on every push
- ✅ Check code formatting and linting
- ✅ Perform security scans
- ✅ Validate Django settings
- ✅ Test database migrations

### Docker Deployment

For containerized deployment:

```bash
# Build and run with Docker Compose
docker-compose up --build

# Or build the Docker image
docker build -t trustvault .
docker run -p 8000:8000 trustvault
```

## Usage

### For Users

1. **Login**: Use the admin login or create a new account
2. **Create/Join Rooms**: Browse available chat rooms or create new ones
3. **Chat**: Send messages in real-time with other users
4. **Vote**: Use thumbs up/down to vote on messages
5. **Track Reputation**: Monitor your reputation score and trust level

### For Administrators

1. **Access Admin Panel**: http://localhost:8000/admin
2. **Manage Users**: View and manage user accounts and profiles
3. **Monitor Content**: Review flagged messages and toxicity scores
4. **Analytics**: Track room activity and user engagement

## AI Features

### Sentiment Analysis
- Analyzes message sentiment (positive/negative/neutral)
- Uses Twitter RoBERTa model for accurate sentiment detection
- Provides sentiment scores for message moderation

### Toxicity Detection
- Detects toxic content in real-time
- Uses Toxic-BERT model for comprehensive toxicity analysis
- Flags messages with high toxicity scores
- Provides detailed toxicity breakdown (hate, toxic, obscene, etc.)

### Reputation System
- Users start with 100 reputation points
- Positive votes: +2 reputation points
- Negative votes: -2 reputation points
- Reputation levels:
  - High Trust (150+): Green badge
  - Medium Trust (100-149): Yellow badge
  - Low Trust (0-99): Red badge

## Project Structure

```
trustvault_reputation_chat/
├── backend/                 # Django backend
│   ├── chat/               # Chat application
│   │   ├── models.py       # Database models
│   │   ├── views.py        # HTTP views
│   │   ├── consumers.py    # WebSocket consumers
│   │   ├── routing.py      # WebSocket routing
│   │   ├── ml_utils.py     # ML integration
│   │   └── templates/      # HTML templates
│   ├── trustvault/         # Django project settings
│   ├── manage.py           # Django management
│   └── requirements.txt    # Python dependencies
├── ml/                     # Machine learning models
│   ├── sentiment_model.py  # Sentiment analysis
│   └── toxicity_model.py   # Toxicity detection
└── docs/                   # Documentation
```

## Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
```

### Database Configuration

The default configuration uses SQLite. For production, update `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Troubleshooting

### Common Issues

1. **ML Models Not Loading**
   - Ensure you have sufficient RAM (models require ~2GB)
   - Check internet connection for model downloads
   - Models are downloaded automatically on first use

2. **WebSocket Connection Issues**
   - Ensure you're using `python manage.py runserver` (not `daphne`)
   - Check browser console for WebSocket errors

3. **Database Errors**
   - Run `python manage.py makemigrations` and `python manage.py migrate`
   - Check database file permissions

### Performance Tips

- Use Redis for channel layers in production
- Consider using PostgreSQL for better performance
- Implement message pagination for large chat rooms
- Use CDN for static files in production

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions, please open an issue on the GitHub repository.