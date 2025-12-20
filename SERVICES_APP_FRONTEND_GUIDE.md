# Services App - Frontend Implementation Guide

> **Purpose**: This document provides the necessary API details, data models, and functional requirements for an AI agent to implement the frontend for the **Services App**. It covers both the public-facing views and the Admin Panel management interfaces.

---

## 1. Configuration & Authentication

- **Base URL**: `/api/`
- **Authentication**: JWT (JSON Web Token).
  - Public endpoints do not require a token.
  - Authenticated user actions (Like, Comment, Rate) require a token.
  - Admin actions (CRUD, Analytics) require an Admin token.
- **Headers**:
  - `Content-Type: application/json` (or `multipart/form-data` for file uploads)
  - `Authorization: Bearer <token>`
  - `Accept-Language: <lang_code>` (Supported: `en`, `de`, `it`, `ar`, `cs`, `nl`, `pl`)

---

## 2. Multi-Language Support (7 Languages)

The backend uses **django-modeltranslation** to provide content in 7 languages. The API automatically returns translated fields based on the `Accept-Language` header.

### Supported Languages
| Code | Language | 
| :--- | :--- |
| `en` | English (default) |
| `de` | German |
| `it` | Italian |
| `ar` | Arabic |
| `cs` | Czech |
| `nl` | Dutch |
| `pl` | Polish |

### How It Works

#### For Public API (GET requests)
When you send a `GET` request with the `Accept-Language` header, the API returns the translated content:

```http
GET /api/services/categories/
Accept-Language: ar
```

**Response**: The `name`, `subtitle`, and `description` fields will be in Arabic.

```json
{
  "name": "تأجير السيارات",
  "subtitle": "استأجر سيارة لرحلتك",
  "description": "استكشف مصر مع خدمة تأجير السيارات الفاخرة"
}
```

If you don't send the header or send `Accept-Language: en`, you get English by default.

#### For Admin Panel (Create/Update)
When creating or updating translatable content, admins must provide **all language versions** as separate fields:

```json
{
  "name_en": "Car Rental",
  "name_de": "Autovermietung",
  "name_it": "Noleggio Auto",
  "name_ar": "تأجير السيارات",
  "name_cs": "Pronájem aut",
  "name_nl": "Autoverhuur",
  "name_pl": "Wynajem samochodów",
  
  "subtitle_en": "Rent a car for your trip",
  "subtitle_de": "...",
  "subtitle_it": "...",
  // ... and so on for all translatable fields
}
```

> [!IMPORTANT]
> **Do NOT send the base fields** (`name`, `title`, `description`, etc.) when creating/updating content. Only send the language-specific versions (`name_en`, `name_de`, etc.). The base field is auto-populated by django-modeltranslation from the default language (en).

### Translatable Fields by Model

#### ServiceCategory
- `name` (name_en, name_de, name_it, name_ar, name_cs, name_nl, name_pl)
- `subtitle`
- `description`
- `slug` (also translatable for SEO purposes)

#### ServiceItem
- `title`
- `subtitle`
- `description`
- `slug`

#### Testimonial
- `name`
- `title`
- `text`

#### Swiper (Homepage Carousel)
- `title`
- `description`
- `btn_text`

#### Brands (Partners/Sponsors)
- `name`

### Frontend Implementation Guidelines

1. **Language Selector**: Implement a language dropdown in your header. When the user selects a language:
   - Store the selection in localStorage/cookies.
   - Send the `Accept-Language` header with all API requests.
   - Refresh the page or re-fetch data.

2. **Admin Forms**: 
   - Use **tabbed interfaces** for each language.
   - Validate that at least the default language (`en`) is filled.
   - Show all 7 language tabs for translatable fields.

3. **RTL Support**: For Arabic (`ar`), apply RTL (Right-to-Left) CSS:
   ```css
   html[lang="ar"] {
     direction: rtl;
   }
   ```

---

## 3. Data Models (TypeScript Interfaces)

Use these interfaces as the single source of truth for frontend state management.

### Service Category
```typescript
interface ServiceCategory {
  id: number;
  name: string;          // Translatable
  subtitle: string;      // Translatable
  slug: string;          // Unique identifier
  description: string;   // Translatable
  thumbnail: string;     // Image URL
  is_active: boolean;
  order: number;
  featured: boolean;
  created_at: string;
  updated_at: string;
}
```

### Service Item
```typescript
interface ServiceItem {
  id: number;
  category: number;           // Category ID
  category_name?: string;     // Read-only
  title: string;              // Translatable
  subtitle: string;           // Translatable
  slug: string;
  description: string;        // Translatable
  price: string;              // Decimal string, e.g. "150.00"
  discount_price?: string;    // Nullable
  per_person: boolean;
  thumbnail: string;          // Image URL
  gallery_images?: ServiceGallery[];
  
  // Engagement Metrics (Read-only)
  is_liked?: boolean;         // Authenticated user specific
  likes_count: number;
  comments_count: number;
  average_rating: number;
  ratings_count: number;
  user_rating?: number;       // Authenticated user specific
  
  created_at: string;
  updated_at: string;
}

interface ServiceGallery {
  id: number;
  image: string;
  order: number;
}
```

### Engagement & Content
```typescript
interface Like {
  id: number;
  user: number;
  service_item: number;
}

interface Comment {
  id: number;
  user: number;
  user_name?: string;
  user_avatar?: string;
  service_item: number;
  text: string;
  created_at: string;
}

interface Rating {
  id: number;
  user: number;
  service_item: number;
  rating: number; // 1-5
}

interface Testimonial {
  id: number;
  name: string;
  title: string;
  text: string;
  rating: number;
  image: string;
  is_active: boolean;
  order: number;
}

interface Functionality {
    brands: Brand[];
    swiper: Swiper[];
}

interface Brand {
    id: number;
    name: string;
    image: string;
    link: string;
    order: number;
}

interface Swiper {
    id: number;
    title: string;
    description: string;
    image: string;
    link: string;
    btn_text: string;
    is_active: boolean;
    order: number;
}
```

---

## 4. API Endpoints

### A. Service Categories
**Endpoint**: `/api/services/categories/`

| Method | Role | Params | Description |
| :--- | :--- | :--- | :--- |
| `GET` | Public | `?is_active=true` | List/Filter categories. |
| `GET` | Public | `/{slug}/` | Get single category details. |
| `POST` | Admin | - | Create new category. |
| `PATCH` | Admin | `/{slug}/` | Update category. |
| `DELETE` | Admin | `/{slug}/` | Delete category. |

### B. Service Items
**Endpoint**: `/api/services/items/`

| Method | Role | Params | Description |
| :--- | :--- | :--- | :--- |
| `GET` | Public | `?category=<slug>` | List items by category. |
| `GET` | Public | `/{slug}/` | Get item details + gallery + comments. |
| `POST` | Admin | - | Create item. |
| `PATCH` | Admin | `/{slug}/` | Update item. |
| `DELETE` | Admin | `/{slug}/` | Delete item. |

### C. Engagement (Likes, Comments, Ratings)

#### Likes
**Endpoint**: `/api/services/likes/`
- `POST`: Toggle like (Pass `{ service_item: <id> }`). (Auth required)
- `GET`: List user's likes. (Auth required)

#### Comments
**Endpoint**: `/api/services/comments/`
- `GET`: List comments (Filter `?service_item=<id>`).
- `POST`: Add comment (Pass `{ service_item: <id>, text: "..." }`). (Auth required)
- `DELETE`: Delete own comment (or Admin deletes any). `/{id}/`

#### Ratings
**Endpoint**: `/api/services/ratings/`
- `POST`: Rate service (Pass `{ service_item: <id>, rating: 1-5 }`). (Auth required, Upsert logic)
- `DELETE`: Delete own rating. `/{id}/`

### D. Homepage Content (Swiper, Testimonials, Brands)

**Endpoints**: 
- `/api/services/swiper/`
- `/api/services/testimonials/`
- `/api/services/brands/`

| Method | Role | Description |
| :--- | :--- | :--- |
| `GET` | Public | List active items (Admin lists all). |
| `POST` | Admin | Create item (Multipart for images). |
| `PATCH` | Admin | Update item. |
| `DELETE` | Admin | Delete item. |

### E. Contact Forms
**Endpoint**: `/api/services/contact/`

| Method | Role | Description |
| :--- | :--- | :--- |
| `POST` | Public | Open endpoint for submitting contact forms. |
| `GET` | Admin | List all submissions (Filter `?status=new`). |
| `PATCH` | Admin | Update status (`new` -> `in_progress` -> `resolved`). |
| `DELETE` | Admin | Delete submission. |

### F. Analytics Dashboard (Admin Only)
**Endpoint**: `/api/services/admin-analytics/`

- **Method**: `GET`
- **Permission**: Admin only.
- **Returns**: Comprehensive JSON object with:
  - `user_analytics`: User counts, active users.
  - `service_analytics`: Total services, category breakdown.
  - `engagement_analytics`: Total likes/comments/ratings.
  - `contact_analytics`: Contact form stats.
  - `content_analytics`: Counts for testimonials, brands, etc.

---

## 5. Implementation Guidelines for AI Agent

### For Public Frontend
1. **Homepage**: Fetch and display `Swiper` slides, `Featured Categories`, and `Brands`. Show `Testimonials` in a carousel.
2. **Service Listing**: Page to list `Service Categories`. Clicking a category lists `Service Items`. Support filtering.
3. **Service Detail**: Show title, price, description, and `Gallery`.
    - **Interactions**:
        - Show "Like" button (filled if `is_liked` is true).
        - Show Rating stars (user's rating vs average).
        - Comments section with "Add Comment" form.
4. **Contact Us**: Simple form posting to `/api/services/contact/`.

### For Admin Panel
1. **Dashboard**: Use `/api/services/admin-analytics/` to populate charts/stats.
2. **Management Tables**: Create Data Tables for Categories, Items, and Content.
    - Columns: Image (thumbnail), Name/Title, Status (active toggle), Actions (Edit/Delete).
3. **Forms**: Use `multipart/form-data` for creating/editing items with images.
    - **Service Item Form**: Should include a section to upload *multiple* API requests for Gallery images after the main item is created, or a separate Gallery manager.
    - **Translation Forms**: Use tabbed interfaces showing all 7 languages for translatable fields.
4. **Contact Inbox**: A view to list messages, filter by status, and update status.
