# Profile API Documentation

## Setup Complete! ✅

Your Django project is now ready for the Profile API with JWT authentication.

## API Endpoints

### 1. Get JWT Access Token
**Endpoint:** `POST /api/token/`

**Request:**
```json
{
  "username": "your_username",
  "password": "your_password"
}
```

**Response:**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### 2. Get User Profile (JWT Protected)
**Endpoint:** `GET /api/user/profile/`

**Required Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890",
  "profile_picture": "http://localhost:8000/media/profile_pics/john.jpg",
  "language": "en",
  "date_joined": "2025-11-28T12:00:00Z"
}
```

### 3. Refresh Access Token
**Endpoint:** `POST /api/token/refresh/`

**Request:**
```json
{
  "refresh": "your_refresh_token"
}
```

**Response:**
```json
{
  "access": "new_access_token_here"
}
```

## User Model Fields

The CustomUser model includes:
- **name** → `first_name` + `last_name`
- **email** → Standard email field
- **phone** → New field for phone number
- **profile_picture** → Image field (stored in /media/profile_pics/)
- **language** → Choice field (en, ar, fr, es)
- Standard Django User fields (username, email, etc.)

## Testing the API

### Create a Superuser (from terminal)
```bash
python manage.py createsuperuser
```

### Run the Development Server
```bash
python manage.py runserver
```

### Test with cURL

1. **Get Token:**
```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"admin\", \"password\": \"your_password\"}"
```

2. **Get Profile:**
```bash
curl -X GET http://localhost:8000/api/user/profile/ \
  -H "Authorization: Bearer {access_token}"
```

## Key Features

✅ JWT Authentication with access & refresh tokens
✅ Protected API endpoint requiring authentication
✅ Extended user model with profile fields
✅ Profile picture upload support
✅ Multi-language support
✅ Serialized JSON response
✅ Admin panel integration

## Next Steps

1. Create a superuser account
2. Test the token endpoint to get an access token
3. Use the access token to fetch profile data from `/api/user/profile/`
4. Optionally upload a profile picture and update other fields
