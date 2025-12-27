# Distributed Web Crawler System

A scalable price tracking system using Django and Celery for asynchronous task processing. Monitors product prices from Torob and sends email alerts when prices drop.

## Features

- Search products via Torob API
- Track products for price monitoring
- Store price history with timestamps
- Automated crawling every 6 hours (Celery)
- Email alerts when price drops below target

## Tech Stack

- Python 3.11
- Django 5
- Django REST Framework
- Celery
- Redis
- BeautifulSoup
- PostgreSQL / SQLite

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Shaghi-T/torob-price-tracker.git
cd torob-price-tracker
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Start Redis (using Docker):
```bash
docker-compose up -d
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Start Django server:
```bash
python manage.py runserver
```

7. Start Celery worker (new terminal):
```bash
celery -A config worker -l info
```

8. Start Celery beat (new terminal):
```bash
celery -A config beat -l info
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /products/ | List tracked products |
| GET | /products/{id}/ | Product detail with price history |
| GET | /products/search/?q=iphone | Search products on Torob |
| POST | /products/track/ | Add product for tracking |
| GET | /alerts/ | List price alerts |
| POST | /alerts/ | Create price alert |

## Project Structure

```
torob-price-tracker/
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── celery.py
├── tracker/
│   ├── models.py       # Product, PriceHistory, PriceAlert
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── services.py     # Torob API client
│   └── tasks.py        # Celery tasks
├── docker-compose.yml
├── manage.py
└── requirements.txt
```

## Configuration

### Celery Settings (settings.py)
```python
CELERY_BROKER_URL = 'redis://localhost:6379/0'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'

CELERY_BEAT_SCHEDULE = {
    'update-prices-every-6-hours': {
        'task': 'tracker.tasks.update_prices',
        'schedule': 60 * 60 * 6,
    },
}
```

### Docker Compose (docker-compose.yml)
```yaml
version: '3'
services:
  redis:
    image: redis:latest
    ports:
      - "6379:6379"
```

## Author

Shaghayegh Tamouk
