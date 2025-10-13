# Django Polls Application

A Django web application for creating and voting on polls, deployed on AWS Elastic Beanstalk.

[![Build Status](https://travis-ci.org/your-username/djangotutorial.svg?branch=main)](https://travis-ci.org/your-username/djangotutorial)
[![Coverage Status](https://coveralls.io/repos/github/your-username/djangotutorial/badge.svg?branch=main)](https://coveralls.io/github/your-username/djangotutorial?branch=main)

## Features

- Create and manage polls with multiple choice questions
- Vote on polls and view results
- Django admin interface for poll management
- Responsive web design
- Automated testing and deployment

## Live Application

🌐 **Live Demo**: [djangotutorial-dev.us-east-1.elasticbeanstalk.com](http://djangotutorial-dev.us-east-1.elasticbeanstalk.com/polls/)

## Technology Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite (development), RDS-ready (production)
- **Deployment**: AWS Elastic Beanstalk
- **CI/CD**: Travis CI
- **Code Quality**: Black, flake8, coverage.py
- **Testing**: Django TestCase, pytest

## Development Setup

### Prerequisites

- Python 3.10+
- pip
- AWS CLI (for deployment)

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/djangotutorial.git
   cd djangotutorial
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Polls: http://127.0.0.1:8000/polls/
   - Admin: http://127.0.0.1:8000/admin/

## Development Commands

Using the included Makefile:

```bash
make help           # Show all available commands
make test           # Run tests
make test-coverage  # Run tests with coverage
make run            # Start development server
make migrate        # Run database migrations
make check          # Run Django system checks
make lint           # Run linting checks
make format         # Format code with Black
make clean          # Clean temporary files
```

## Code Quality

This project uses several tools to maintain code quality:

- **Black**: Code formatting
- **flake8**: Linting
- **isort**: Import sorting
- **coverage.py**: Test coverage
- **pytest**: Testing framework

### Running Code Quality Checks

```bash
# Format code
black .

# Check formatting without changes
black --check .

# Run linting
flake8 .

# Sort imports
isort .

# Check import sorting
isort --check-only .

# Run tests with coverage
coverage run --source='.' manage.py test
coverage report -m
```

## Testing

The project includes comprehensive tests for:

- Model functionality
- View behavior
- URL routing
- Admin interface
- Voting functionality

Run tests:
```bash
python manage.py test
```

Run tests with coverage:
```bash
coverage run --source='.' manage.py test
coverage report -m
coverage html  # Generate HTML report
```

## Deployment

### AWS Elastic Beanstalk

The application is configured for deployment on AWS Elastic Beanstalk with:

- Python 3.12 runtime
- Automatic database migrations
- Static file collection
- Environment-specific settings

Deploy manually:
```bash
eb deploy
```

### CI/CD Pipeline

Travis CI automatically:

1. Runs code quality checks (Black, flake8, isort)
2. Executes test suite
3. Generates coverage reports
4. Deploys to AWS Elastic Beanstalk (main branch only)

## Project Structure

```
djangotutorial/
├── mysite/                 # Django project settings
├── polls/                  # Polls application
│   ├── models.py          # Question and Choice models
│   ├── views.py           # View classes and functions
│   ├── urls.py            # URL patterns
│   ├── templates/         # HTML templates
│   └── tests.py           # Test cases
├── .ebextensions/         # AWS Elastic Beanstalk config
├── .elasticbeanstalk/     # EB CLI configuration
├── static/                # Static files
├── .travis.yml            # Travis CI configuration
├── requirements.txt       # Python dependencies
├── Makefile              # Development commands
└── README.md             # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and code quality checks
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Django Documentation
- AWS Elastic Beanstalk Documentation
- Travis CI Documentation

