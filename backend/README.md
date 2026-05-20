# ReachIQ Backend API

AI-powered bulk email automation platform backend built with FastAPI and MongoDB.

## Project Structure

```
backend/
├── app/
│   ├── models/          # MongoDB document models
│   ├── routes/          # API endpoint routers
│   ├── services/        # Business logic & database operations
│   ├── schemas/         # Pydantic validation schemas
│   ├── middleware/      # Authentication & error handling
│   ├── utils/           # Helper functions (auth, email, exceptions)
│   ├── config.py        # Application configuration
│   ├── database.py      # MongoDB connection
│   └── main.py          # FastAPI application entry point
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
└── README.md           # This file
```

## Setup Instructions

### 1. Prerequisites
- Python 3.9+
- MongoDB (local or Atlas cloud)
- Gmail account with App Password enabled

### 2. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and update:
```env
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=reachiq
SECRET_KEY=your_super_secret_key_here
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
FRONTEND_URL=http://localhost:5173
```

**Gmail App Password Setup:**
1. Enable 2-Factor Authentication on your Gmail account
2. Go to: https://myaccount.google.com/apppasswords
3. Generate App Password for "Mail" app
4. Use this password in `.env`

### 4. Run the Backend

```bash
cd backend
python -m app.main
```

Server will start at: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout
- `GET /api/auth/me` - Get current user

### User Management
- `GET /api/users/profile` - Get user profile
- `PUT /api/users/profile` - Update profile
- `GET /api/users/settings` - Get settings
- `PUT /api/users/settings` - Update settings

### HR Contacts
- `GET /api/hr-contacts` - List all contacts
- `POST /api/hr-contacts` - Create contact
- `GET /api/hr-contacts/{id}` - Get specific contact
- `PUT /api/hr-contacts/{id}` - Update contact
- `DELETE /api/hr-contacts/{id}` - Delete contact
- `GET /api/hr-contacts/search` - Search contacts
- `POST /api/hr-contacts/upload/csv` - Bulk upload CSV

### Emails
- `POST /api/emails/send` - Send bulk emails
- `GET /api/emails/logs` - Get email logs
- `GET /api/emails/analytics` - Get analytics
- `GET /api/emails/templates/default` - Get default templates
- `POST /api/emails/generate` - Generate email using AI

## Database Schema

### Users Collection
```javascript
{
  _id: ObjectId,
  email: String,
  username: String,
  password_hash: String,
  profile: {
    first_name: String,
    last_name: String,
    phone: String,
    bio: String,
    resume_id: ObjectId
  },
  settings: {
    email_delay: Number,
    daily_limit: Number,
    dark_mode: Boolean
  },
  created_at: DateTime,
  updated_at: DateTime,
  is_active: Boolean
}
```

### HR Contacts Collection
```javascript
{
  _id: ObjectId,
  user_id: ObjectId,
  name: String,
  company: String,
  email: String,
  role: String,
  notes: String,
  status: String,
  created_at: DateTime,
  updated_at: DateTime
}
```

### Email Logs Collection
```javascript
{
  _id: ObjectId,
  user_id: ObjectId,
  recipient_email: String,
  recipient_name: String,
  subject: String,
  company: String,
  status: String, // "pending", "sent", "failed", "scheduled"
  resume_attached: Boolean,
  error_message: String,
  opened: Boolean,
  replied: Boolean,
  clicked: Boolean,
  sent_at: DateTime,
  created_at: DateTime,
  updated_at: DateTime
}
```

## Key Features

### ✅ Authentication
- User registration & login
- JWT token-based auth
- Password hashing with bcrypt
- Protected routes middleware

### ✅ Email Service
- SMTP integration with Gmail
- Async email sending
- Batch email processing with delays
- Email personalization with variables
- Resume attachment support

### ✅ Contact Management
- Create/Read/Update/Delete contacts
- CSV bulk import
- Search & filter contacts
- User-specific contact isolation

### ✅ Email Templates
- Default templates for different scenarios
- Custom template creation
- Template variables support

### ✅ Analytics
- Email delivery tracking
- Success rate calculation
- Daily statistics
- Company-wise analytics

## Environment Variables Reference

| Variable | Description | Example |
|----------|-------------|---------|
| MONGODB_URL | MongoDB connection string | mongodb://localhost:27017 |
| DATABASE_NAME | Database name | reachiq |
| SECRET_KEY | JWT secret key | your_secret_key |
| ALGORITHM | JWT algorithm | HS256 |
| SMTP_SERVER | SMTP server address | smtp.gmail.com |
| SMTP_PORT | SMTP port | 587 |
| EMAIL_USERNAME | Email account | your_email@gmail.com |
| EMAIL_PASSWORD | Email app password | your_app_password |
| EMAIL_FROM_NAME | Sender name | ReachIQ |
| FRONTEND_URL | Frontend URL | http://localhost:5173 |
| GEMINI_API_KEY | Google Gemini API key | optional |
| OPENAI_API_KEY | OpenAI API key | optional |

## Error Handling

The API returns standard HTTP status codes:

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `404` - Not Found
- `409` - Conflict (duplicate)
- `500` - Server Error

Error responses include details:
```json
{
  "detail": "Error message here"
}
```

## Security Considerations

1. **Password Hashing**: Uses bcrypt for secure password storage
2. **JWT Tokens**: Stateless authentication with expiration
3. **CORS**: Configure allowed origins in production
4. **Input Validation**: Pydantic schemas validate all inputs
5. **Rate Limiting**: Implement in production
6. **SQL Injection**: MongoDB prevents injection attacks
7. **HTTPS**: Use HTTPS in production

## Dependencies

- **fastapi**: Web framework
- **pymongo**: MongoDB driver
- **pydantic**: Data validation
- **python-jose**: JWT handling
- **passlib**: Password hashing
- **aiosmtplib**: Async SMTP
- **python-dotenv**: Environment variables

## Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB is running: `mongod`
- Check connection string in `.env`
- Verify firewall allows connection

### Email Sending Fails
- Verify Gmail app password is correct
- Enable "Less secure app access" if needed
- Check SMTP credentials in `.env`
- Ensure 2FA is enabled on Gmail

### CORS Errors
- Check `FRONTEND_URL` in `.env`
- Update CORS allowed origins if needed
- Ensure frontend URL matches exactly

## Development Tips

1. **API Documentation**: Visit `/docs` for interactive Swagger UI
2. **Database Exploration**: Use MongoDB Compass to view collections
3. **Logging**: Check console logs for detailed error messages
4. **Testing**: Use Postman or curl to test endpoints

## Production Deployment

1. Set `SECRET_KEY` to a strong random value
2. Configure proper MongoDB Atlas connection
3. Enable HTTPS
4. Set environment variables securely
5. Use production SMTP service
6. Implement rate limiting
7. Enable CORS properly
8. Set up logging and monitoring

## Support & Contribution

For issues or improvements, please create an issue or pull request.

## License

MIT License
