# Trips & Services Backend - Setup Guide

## Prerequisites

- Python 3.12+
- PostgreSQL 12+
- pip and virtualenv

## Installation Steps

### 1. Clone or Navigate to Project
```bash
cd /home/ahmed-ewies/ahmed/work/egypttrip-back
```

### 2. Activate Virtual Environment
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Database

**Option A: Use Default PostgreSQL Settings**

The project is configured with:
- Database: `egypttrip_db`
- User: `postgres`
- Password: `postgres`
- Host: `localhost`
- Port: `5432`

Create the database:
```bash
sudo -u postgres psql
CREATE DATABASE egypttrip_db;
\q
```

**Option B: Use Custom Credentials**

Edit `egypttrip_back/settings.py` and update the `DATABASES` configuration:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 5. Run Migrations
```bash
python manage.py migrate
```

This creates:
- User table
- Service tables (Category, Item, Gallery, Like, Comment)
- Translation columns for all 7 languages

### 6. Create Superuser
```bash
python manage.py createsuperuser
```

Enter:
- Email: `admin@example.com`
- Name: `Admin User`
- Password: (your secure password)

### 7. Run Development Server
```bash
python manage.py runserver
```

The server will start at: `http://127.0.0.1:8000`

---

## First Steps After Setup

### 1. Access Admin Panel
Visit: `http://127.0.0.1:8000/admin/`

Login with superuser credentials.

### 2. Create a Service Category

1. Go to "Service Categories"
2. Click "Add Service Category"
3. Fill in translations for all languages:
   - Name (English): `Car Rental`
   - Name (Arabic): `تأجير السيارات`
   - Name (German): `Autovermietung`
   - (etc.)
4. Slug will auto-generate: `car-rental`
5. Save

### 3. Create a Service Item

1. Go to "Service Items"
2. Click "Add Service Item"
3. Select category
4. Fill in translations:
   - Title (English): `BMW X5 2024`
   - Description (English): `Luxury SUV rental with full insurance`
   - (Add other languages)
5. Set price: `150.00`
6. Upload thumbnail image
7. Add gallery images (inline)
8. Save

### 4. Test API Endpoints

#### Get Services (English)
```bash
curl http://127.0.0.1:8000/api/services/items/
```

#### Get Services (Arabic)
```bash
curl -H "Accept-Language: ar" http://127.0.0.1:8000/api/services/items/
```

#### Get JWT Token
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "yourpassword"}'
```

### 5. View API Documentation

Visit: `http://127.0.0.1:8000/api/schema/swagger-ui/`

This provides an interactive interface to:
- Browse all endpoints
- View request/response schemas
- Test endpoints directly

---

## Project Structure

```
egypttrip-back/
├── accounts/                 # User authentication app
│   ├── models.py            # Custom User model
│   ├── serializers.py       # User serializers
│   ├── views.py             # Auth views
│   └── urls.py              # Auth routes
├── services/                # Services app (NEW)
│   ├── models.py            # Service models
│   ├── translation.py       # Translation config
│   ├── serializers.py       # API serializers
│   ├── views.py             # ViewSets
│   ├── urls.py              # Service routes
│   └── admin.py             # Admin config
├── egypttrip_back/          # Main project
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL config
│   └── wsgi.py              # WSGI config
├── media/                   # Uploaded files (auto-created)
│   └── services/
│       ├── thumbnails/
│       └── gallery/
├── requirements.txt         # Dependencies
├── manage.py               # Django CLI
└── API_REFERENCE.md        # API documentation
```

---

## Environment Variables (Production)

For production deployment, use environment variables:

```bash
# .env file
DB_NAME=egypttrip_db
DB_USER=postgres
DB_PASSWORD=secure_password
DB_HOST=localhost
DB_PORT=5432
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

Update `settings.py`:
```python
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY')
DEBUG = os.getenv('DEBUG', 'False') == 'True'
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '').split(',')

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}
```

---

## Common Issues & Solutions

### Issue: PostgreSQL Connection Failed

**Error:** `connection to server failed: FATAL: password authentication failed`

**Solution:**
1. Check PostgreSQL is running: `sudo systemctl status postgresql`
2. Verify credentials in `settings.py`
3. Ensure database exists: `sudo -u postgres psql -l`

### Issue: Migration Errors

**Error:** `No such table: services_servicecategory`

**Solution:**
```bash
python manage.py migrate --run-syncdb
```

### Issue: Static Files Not Loading in Admin

**Solution:**
```bash
python manage.py collectstatic
```

### Issue: Image Upload Permission Denied

**Solution:**
```bash
chmod -R 755 media/
```

---

## Development Tips

### Use Django Shell for Testing
```bash
python manage.py shell

# Test translation
from services.models import ServiceCategory
cat = ServiceCategory.objects.first()
print(cat.name_en)  # English
print(cat.name_ar)  # Arabic
```

### Check Current Language
```bash
from django.utils.translation import get_language
print(get_language())
```

### Reset Database (Development Only)
```bash
python manage.py flush
python manage.py migrate
python manage.py createsuperuser
```

---

## Next Steps

1. **Add Sample Data**: Use admin panel to create 10-15 sample services
2. **Test All Languages**: Verify translations work for all 7 languages
3. **Test API**: Use Swagger UI or Postman to test all endpoints
4. **Frontend Integration**: Connect your frontend using the API reference
5. **Add Tests**: Write unit tests for models, serializers, and views

---

## Support & Documentation

- **API Reference**: See `API_REFERENCE.md`
- **Django Docs**: https://docs.djangoproject.com/
- **DRF Docs**: https://www.django-rest-framework.org/
- **Translation Docs**: https://django-modeltranslation.readthedocs.io/

---

## Production Deployment Checklist

- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use environment variables for secrets
- [ ] Set up proper media storage (S3, etc.)
- [ ] Configure HTTPS
- [ ] Set up Gunicorn/uWSGI
- [ ] Configure Nginx reverse proxy
- [ ] Enable CORS headers (if frontend on different domain)
- [ ] Set up logging
- [ ] Configure database backups
- [ ] Add rate limiting
- [ ] Enable caching (Redis)
