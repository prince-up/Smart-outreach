# 🚀 ReachIQ - AI-Powered HR Outreach Platform

**Smart Outreach. Better Opportunities.**

A full-stack application that helps students and job seekers automatically send personalized, bulk emails to HR managers and recruiters with AI-generated content, scheduling, and comprehensive analytics.

[![Python](https://img.shields.io/badge/Python-3.9+-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18+-blue)](https://react.dev/)
[![MongoDB](https://img.shields.io/badge/MongoDB-4.6+-green)](https://www.mongodb.com/)
[![License](https://img.shields.io/badge/License-MIT-blue)](LICENSE)

---

## ✨ Features

### 🔐 **Authentication & Security**
- User registration and login with JWT tokens
- Password hashing with bcrypt
- Protected routes and API endpoints
- Session management with auto-logout

### 📧 **Email Automation**
- Bulk email sending to multiple HR contacts
- Email personalization with variables (name, company, role)
- Resume attachment support
- Email scheduling with configurable delays
- Async email processing to prevent spam detection

### 🤖 **AI Email Generation**
- AI-powered email templates for different scenarios
- Professional email generation for internships, SDE roles, and cold outreach
- Tone customization (professional, friendly, confident)
- Gemini/OpenAI integration ready

### 👥 **Contact Management**
- Add HR contacts manually
- Bulk import from CSV/Excel
- Search and filter contacts
- Organize by company, role, and custom notes
- Edit and delete contacts

### 📊 **Analytics Dashboard**
- Real-time email statistics
- Success rate tracking
- Failed/pending email logs
- Daily activity charts
- Company-wise analytics
- Email delivery status tracking

### 📋 **Email Templates**
- Pre-built templates for common scenarios
- Custom template creation
- Variable support for personalization
- Template library management

### ⚙️ **User Settings**
- Email delay configuration
- Daily send limits
- Dark mode toggle
- Profile management

---

## 📁 Project Structure

```
Smart-outreach/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── models/            # MongoDB models
│   │   ├── routes/            # API endpoints
│   │   ├── services/          # Business logic
│   │   ├── schemas/           # Pydantic validation
│   │   ├── middleware/        # Auth & error handling
│   │   ├── utils/             # Helpers (email, auth, etc)
│   │   ├── config.py          # Configuration
│   │   ├── database.py        # MongoDB connection
│   │   └── main.py            # FastAPI app
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── frontend/                   # React + Vite frontend
│   ├── src/
│   │   ├── components/        # Reusable components
│   │   ├── pages/             # Page components
│   │   ├── services/          # API client
│   │   ├── context/           # React context
│   │   ├── styles/            # CSS & Tailwind
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── public/
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── README.md
│
└── README.md                   # This file
```

---

## 🛠️ Tech Stack

### **Backend**
- **Framework**: FastAPI (Python)
- **Database**: MongoDB
- **Authentication**: JWT (python-jose)
- **Password Hashing**: Bcrypt
- **Email**: SMTP (Gmail integration)
- **Server**: Uvicorn
- **Async**: AsyncIO, Aiosmtplib

### **Frontend**
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **Icons**: Lucide React
- **Charts**: Chart.js
- **Notifications**: React Hot Toast

### **Database**
- **MongoDB**: Document-based NoSQL database
- **Collections**: Users, HR Contacts, Emails, Templates, Campaigns

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+ & npm
- MongoDB (local or Atlas)
- Gmail account with App Password

### Backend Setup

```bash
# 1. Navigate to backend
cd backend

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
# Edit .env with your configuration

# 4. Start MongoDB (if local)
mongod

# 5. Run backend server
python -m app.main
```

Backend runs at: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

### Frontend Setup

```bash
# 1. Navigate to frontend
cd frontend

# 2. Install dependencies
npm install

# 3. Start development server
npm run dev
```

Frontend runs at: `http://localhost:5173`

### Access the Application

1. Open browser: `http://localhost:5173`
2. Register a new account
3. Login with your credentials
4. Start creating outreach campaigns!

---

## 📖 API Documentation

### **Authentication**
```
POST   /api/auth/register     - Register new user
POST   /api/auth/login        - Login user
POST   /api/auth/logout       - Logout
GET    /api/auth/me           - Get current user
```

### **Users**
```
GET    /api/users/profile     - Get profile
PUT    /api/users/profile     - Update profile
GET    /api/users/settings    - Get settings
PUT    /api/users/settings    - Update settings
```

### **HR Contacts**
```
GET    /api/hr-contacts               - List contacts
POST   /api/hr-contacts               - Create contact
GET    /api/hr-contacts/{id}          - Get contact
PUT    /api/hr-contacts/{id}          - Update contact
DELETE /api/hr-contacts/{id}          - Delete contact
GET    /api/hr-contacts/search?q=...  - Search contacts
POST   /api/hr-contacts/upload/csv    - Bulk upload
```

### **Emails**
```
POST   /api/emails/send              - Send emails
GET    /api/emails/logs              - Get email logs
GET    /api/emails/analytics         - Get analytics
GET    /api/emails/templates/default - Get templates
POST   /api/emails/generate          - Generate with AI
```

---

## 🔧 Environment Variables

### Backend (.env)

```env
# MongoDB
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=reachiq

# JWT
SECRET_KEY=your_super_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Email (Gmail SMTP)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_FROM_NAME=ReachIQ

# URLs
FRONTEND_URL=http://localhost:5173

# AI (Optional)
GEMINI_API_KEY=your_gemini_key
OPENAI_API_KEY=your_openai_key

# Server
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
```

---

## 📚 Database Schema

### Users
```json
{
  "_id": "ObjectId",
  "email": "user@example.com",
  "username": "username",
  "password_hash": "hashed_password",
  "profile": {
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+1234567890",
    "bio": "Student",
    "resume_id": "ObjectId"
  },
  "settings": {
    "email_delay": 5,
    "daily_limit": 100,
    "dark_mode": true
  },
  "created_at": "2024-01-01T00:00:00Z",
  "is_active": true
}
```

### HR Contacts
```json
{
  "_id": "ObjectId",
  "user_id": "ObjectId",
  "name": "Jane HR Manager",
  "company": "Tech Company",
  "email": "jane@company.com",
  "role": "HR Manager",
  "notes": "Follow up after 1 week",
  "status": "active",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### Email Logs
```json
{
  "_id": "ObjectId",
  "user_id": "ObjectId",
  "recipient_email": "hr@company.com",
  "recipient_name": "Jane",
  "subject": "Interested in Internship",
  "company": "Tech Company",
  "status": "sent",
  "resume_attached": true,
  "sent_at": "2024-01-01T00:00:00Z",
  "opened": false,
  "replied": false,
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

## 🎨 UI/UX Features

- **Modern SaaS Design**: Premium startup-style interface
- **Dark Mode**: Eye-friendly dark theme by default
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Smooth Animations**: Subtle transitions and loading states
- **Real-time Feedback**: Toast notifications for all actions
- **Interactive Charts**: Visual analytics and statistics
- **Data Tables**: Sortable and filterable contact lists

---

## 🔒 Security Features

✅ **Password Security**
- Bcrypt hashing with salt rounds
- No plaintext passwords stored
- Strong password requirements

✅ **API Security**
- JWT token-based authentication
- Protected routes middleware
- Input validation with Pydantic

✅ **Database Security**
- MongoDB injection prevention
- User data isolation
- Secure connection strings

✅ **CORS Configuration**
- Controlled cross-origin requests
- Frontend origin validation

---

## 📊 Workflow Example

1. **Sign Up** → Register account
2. **Add Contacts** → Upload HR contacts from CSV or add manually
3. **Create Campaign** → Select contacts and customize email
4. **Generate Email** → Use AI to generate professional content
5. **Schedule Sending** → Configure delays to avoid spam
6. **Send Campaign** → Execute bulk email sending
7. **Track Analytics** → Monitor delivery and responses
8. **Follow Up** → Create follow-up campaigns based on metrics

---

## 🚀 Production Deployment

### Backend (FastAPI)
```bash
# Build Docker image
docker build -t reachiq-backend .

# Run with Uvicorn
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Deploy to: Heroku, Railway, Render, AWS, GCP, etc.
```

### Frontend (React)
```bash
# Build for production
npm run build

# Output in 'dist' folder
# Deploy to: Vercel, Netlify, GitHub Pages, AWS S3, etc.
```

### Database
```bash
# Use MongoDB Atlas for cloud hosting
# https://www.mongodb.com/cloud/atlas
```

---

## 📝 Sample CSV Format for Bulk Import

```csv
name,company,email,role,notes
John Smith,Tech Corp,john@techcorp.com,HR Manager,Connect on LinkedIn
Jane Doe,Startup Inc,jane@startup.io,Talent Recruiter,Referenced by mentor
Bob Johnson,Fortune 500,bob@fortune.com,HR Director,Follow up after 1 week
```

---

## 🐛 Troubleshooting

### "MongoDB Connection Error"
- Ensure MongoDB is running: `mongod`
- Check `MONGODB_URL` in `.env`
- Verify network connection

### "Email Sending Failed"
- Verify Gmail App Password is correct
- Enable 2FA on Gmail account
- Check SMTP settings in `.env`

### "Frontend Can't Connect to Backend"
- Ensure backend is running on port 8000
- Check Vite proxy config
- Verify CORS settings

### "Token Expiry Issues"
- Backend: Adjust `ACCESS_TOKEN_EXPIRE_MINUTES`
- Clear localStorage and login again
- Check system time synchronization

---

## 📈 Performance Optimization Tips

1. **Email Sending**
   - Adjust `email_delay` in settings
   - Use `daily_limit` to prevent rate limiting
   - Batch send emails with random delays

2. **Database**
   - Add indexes for frequent queries
   - Archive old email logs
   - Optimize MongoDB query performance

3. **Frontend**
   - Enable lazy loading for routes
   - Optimize images
   - Minimize CSS/JS bundles

4. **API**
   - Implement caching
   - Add pagination
   - Use background tasks

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/YourFeature`
3. Commit changes: `git commit -m 'Add YourFeature'`
4. Push branch: `git push origin feature/YourFeature`
5. Create a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** - see [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Prince Yadav**
- **GitHub**: [@prince-up](https://github.com/prince-up)
- **LinkedIn**: [Prince Yadav](https://www.linkedin.com/in/prince-yadav-4t/)
- **Twitter**: [@prince__up](https://x.com/prince__up)
- **Email**: [Contact](mailto:prince@example.com)

---

## 🙏 Acknowledgments

- FastAPI documentation and community
- React and Vite communities
- MongoDB for database solution
- Tailwind CSS for styling framework
- All open-source contributors

---

## 📞 Support

For support, email support@reachiq.io or open an issue on GitHub.

---

**Made with ❤️ by Prince Yadav**

⭐ If you find this project helpful, please give it a star! ⭐
