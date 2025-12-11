# Quick API Reference - Trips & Services Backend

## Base URL
```
http://localhost:8000/api
```

## Authentication Endpoints

### Register User (if accounts app has registration)
```bash
POST /api/register/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepass123",
  "name": "John Doe"
}
```

### Get JWT Token
```bash
POST /api/token/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepass123"
}

# Response:
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Refresh Token
```bash
POST /api/token/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

## Service Categories

### List All Categories
```bash
GET /services/categories/
Accept-Language: en  # or de, it, ar, cs, nl, pl

# Response:
{
  "count": 3,
  "results": [
    {
      "id": 1,
      "name": "Car Rental",  # Translated based on Accept-Language
      "slug": "car-rental",
      "created_at": "2025-12-11T00:00:00Z",
      "updated_at": "2025-12-11T00:00:00Z"
    }
  ]
}
```

### Get Single Category
```bash
GET /services/categories/car-rental/
Accept-Language: ar
```

### Create Category (Admin Only)
```bash
POST /services/categories/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "name_en": "Car Rental",
  "name_ar": "تأجير السيارات",
  "name_de": "Autovermietung",
  "name_it": "Noleggio Auto",
  "name_cs": "Půjčovna aut",
  "name_nl": "Autoverhuur",
  "name_pl": "Wynajem samochodów",
  "slug": "car-rental"
}
```

---

## Service Items

### List Services
```bash
# All services
GET /services/items/
Accept-Language: en

# Filter by category
GET /services/items/?category__slug=car-rental
Accept-Language: de

# Response:
{
  "count": 10,
  "next": "http://localhost:8000/api/services/items/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "category": 1,
      "category_name": "Car Rental",
      "title": "BMW X5 2024",
      "description": "Luxury SUV with premium features...",
      "price": "150.00",
      "thumbnail": "http://localhost:8000/media/services/thumbnails/bmw.jpg",
      "is_liked": true,
      "likes_count": 45,
      "comments_count": 12,
      "created_at": "2025-12-10T00:00:00Z",
      "updated_at": "2025-12-10T00:00:00Z"
    }
  ]
}
```

### Get Service Detail
```bash
GET /services/items/1/
Accept-Language: it

# Response includes gallery_images and recent_comments:
{
  "id": 1,
  "category": 1,
  "category_name": "Noleggio Auto",
  "title": "BMW X5 2024",
  "description": "SUV di lusso...",
  "price": "150.00",
  "thumbnail": "http://localhost:8000/media/services/thumbnails/bmw.jpg",
  "is_liked": false,
  "likes_count": 45,
  "comments_count": 12,
  "gallery_images": [
    {
      "id": 1,
      "image": "http://localhost:8000/media/services/gallery/bmw_1.jpg",
      "order": 0
    },
    {
      "id": 2,
      "image": "http://localhost:8000/media/services/gallery/bmw_2.jpg",
      "order": 1
    }
  ],
  "recent_comments": [
    {
      "id": 5,
      "user": 3,
      "user_email": "customer@example.com",
      "user_name": "Jane Smith",
      "service_item": 1,
      "text": "Excellent service!",
      "created_at": "2025-12-11T01:00:00Z",
      "updated_at": "2025-12-11T01:00:00Z"
    }
  ],
  "created_at": "2025-12-10T00:00:00Z",
  "updated_at": "2025-12-10T00:00:00Z"
}
```

### Create Service (Admin Only)
```bash
POST /services/items/
Authorization: Bearer {access_token}
Content-Type: multipart/form-data

category: 1
title_en: BMW X5 2024
title_ar: بي ام دبليو اكس 5 2024
title_de: BMW X5 2024
title_it: BMW X5 2024
title_cs: BMW X5 2024
title_nl: BMW X5 2024
title_pl: BMW X5 2024
description_en: Luxury SUV with all amenities
description_ar: سيارة دفع رباعي فاخرة مع جميع وسائل الراحة
description_de: Luxus-SUV mit allen Annehmlichkeiten
description_it: SUV di lusso con tutti i comfort
description_cs: Luxusní SUV se vším vybavením
description_nl: Luxe SUV met alle voorzieningen
description_pl: Luksusowy SUV ze wszystkimi udogodnieniami
price: 150.00
thumbnail: <binary_file>
```

---

## Likes

### List My Likes
```bash
GET /services/likes/
Authorization: Bearer {access_token}

# Response:
{
  "count": 3,
  "results": [
    {
      "id": 10,
      "user": 2,
      "user_email": "user@example.com",
      "service_item": 1,
      "service_title": "BMW X5 2024",
      "created_at": "2025-12-11T00:30:00Z"
    }
  ]
}
```

### Like/Unlike Service (Toggle)
```bash
# First call: Like
POST /services/likes/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "service_item": 1
}

# Response (first call):
{
  "message": "Service liked successfully",
  "liked": true,
  "data": {
    "id": 10,
    "user": 2,
    "user_email": "user@example.com",
    "service_item": 1,
    "service_title": "BMW X5 2024",
    "created_at": "2025-12-11T02:00:00Z"
  }
}

# Second call: Unlike (same request)
# Response (second call):
{
  "message": "Service unliked successfully",
  "liked": false
}
```

### Unlike (Alternative Method)
```bash
DELETE /services/likes/10/
Authorization: Bearer {access_token}
```

---

## Comments

### List Comments
```bash
# All comments
GET /services/comments/

# Filter by service item
GET /services/comments/?service_item=1

# Response:
{
  "count": 12,
  "results": [
    {
      "id": 5,
      "user": 3,
      "user_email": "customer@example.com",
      "user_name": "Jane Smith",
      "service_item": 1,
      "text": "Excellent service! Highly recommended.",
      "created_at": "2025-12-11T01:00:00Z",
      "updated_at": "2025-12-11T01:00:00Z"
    }
  ]
}
```

### Create Comment
```bash
POST /services/comments/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "service_item": 1,
  "text": "Great experience! The car was in perfect condition."
}

# Response:
{
  "id": 13,
  "user": 2,
  "user_email": "user@example.com",
  "user_name": "John Doe",
  "service_item": 1,
  "text": "Great experience! The car was in perfect condition.",
  "created_at": "2025-12-11T02:05:00Z",
  "updated_at": "2025-12-11T02:05:00Z"
}
```

### Delete Comment
```bash
# Users can delete only their own comments
# Admins can delete any comment
DELETE /services/comments/13/
Authorization: Bearer {access_token}
```

---

## Language Support

Send the `Accept-Language` header with any request to get translated content:

```bash
# English (default)
curl http://localhost:8000/api/services/items/

# German
curl -H "Accept-Language: de" http://localhost:8000/api/services/items/

# Italian
curl -H "Accept-Language: it" http://localhost:8000/api/services/items/

# Arabic
curl -H "Accept-Language: ar" http://localhost:8000/api/services/items/

# Czech
curl -H "Accept-Language: cs" http://localhost:8000/api/services/items/

# Dutch
curl -H "Accept-Language: nl" http://localhost:8000/api/services/items/

# Polish
curl -H "Accept-Language: pl" http://localhost:8000/api/services/items/
```

---

## API Documentation

### Interactive Swagger UI
```
http://localhost:8000/api/schema/swagger-ui/
```

### ReDoc
```
http://localhost:8000/api/schema/redoc/
```

### OpenAPI Schema (JSON)
```
http://localhost:8000/api/schema/
```

---

## Common Response Codes

- `200 OK` - Successful GET, PUT, PATCH, DELETE
- `201 Created` - Successful POST
- `204 No Content` - Successful DELETE
- `400 Bad Request` - Invalid data
- `401 Unauthorized` - Missing or invalid authentication
- `403 Forbidden` - Insufficient permissions
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

## cURL Examples

### Complete Workflow Example

```bash
# 1. Get JWT token
TOKEN=$(curl -s -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "admin123"}' \
  | jq -r '.access')

# 2. List services in Arabic
curl -H "Accept-Language: ar" \
  http://localhost:8000/api/services/items/

# 3. Get service detail
curl -H "Accept-Language: de" \
  http://localhost:8000/api/services/items/1/

# 4. Like a service
curl -X POST http://localhost:8000/api/services/likes/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"service_item": 1}'

# 5. Add a comment
curl -X POST http://localhost:8000/api/services/comments/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"service_item": 1, "text": "Amazing service!"}'

# 6. Get my likes
curl -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/services/likes/
```

---

## Notes

- All timestamps are in UTC
- Pagination is set to 20 items per page by default
- The `is_liked` field is only accurate for authenticated users
- Anonymous users can view services but cannot like or comment
- Admin users (staff=True) have full CRUD access to all resources
