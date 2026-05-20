# 🚀 ReachIQ - Quick Start Guide

Complete step-by-step setup guide to get ReachIQ running locally.

## Prerequisites Checklist

- [ ] Python 3.9+ installed
- [ ] Node.js 16+ and npm installed
- [ ] MongoDB installed or MongoDB Atlas account
- [ ] Gmail account with App Password enabled
- [ ] Git installed

## Step 1: Clone Repository

```bash
# Clone the project (if not already done)
git clone https://github.com/prince-up/Smart-outreach.git
cd Smart-outreach
```

## Step 2: Setup MongoDB

### Option A: Local MongoDB
```bash
# Install MongoDB from https://www.mongodb.com/try/download/community
# Start MongoDB
mongod
```

### Option B: MongoDB Atlas (Cloud)
1. Go to https://www.mongodb.com/cloud/atlas
2. Create a free account
3. Create a cluster
4. Get connection string
5. Copy connection string to `.env`

## Step 3: Gmail App Password Setup

1. Go to https://myaccount.google.com
2. Enable 2-Factor Authentication
3. Go to https://myaccount.google.com/apppasswords
4. Select "Mail" and "Windows Computer" (or your device)
5. Generate password (16 characters)
6. Copy and save this password

## Step 4: Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy example environment file
cp .env.example .env

# Edit .env with your settings
# Update:
# - MONGODB_URL (if using Atlas)
# - SECRET_KEY (generate a secure key)
# - EMAIL_USERNAME (your Gmail)
# - EMAIL_PASSWORD (App Password from step 3)

# Start backend server
python -m app.main
```

Expected output:
```
✓ Connected to MongoDB successfully
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### Test Backend
- Open: http://localhost:8000/docs
- You should see Swagger UI with all API endpoints

## Step 5: Frontend Setup

```bash
# Open new terminal
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Expected output:
```
VITE v5.0.0  ready in 123 ms

➜  Local:   http://localhost:5173/
➜  press h to show help
```

## Step 6: Access Application

1. **Open in Browser**: http://localhost:5173
2. **Register Account**: 
   - Click "Sign Up"
   - Create username, email, password
3. **Login**: Use your credentials to sign in
4. **Start Using App**:
   - Add HR contacts
   - Create email campaigns
   - Track analytics

---

## Full Development Workflow

### Terminal 1: Backend
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python -m app.main
```

### Terminal 2: Frontend
```bash
cd frontend
npm run dev
```

### Terminal 3: MongoDB (if local)
```bash
mongod
```

---

## Common Setup Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'fastapi'"
**Solution:**
```bash
# Make sure virtual environment is activated
# Reinstall requirements
pip install -r requirements.txt
```

### Issue: "MongoDB connection refused"
**Solution:**
- Ensure MongoDB is running
- Check if `mongod` is started
- Verify `MONGODB_URL` in `.env`

### Issue: "Failed to send email"
**Solution:**
1. Verify Gmail App Password is correct (not regular password)
2. Enable "Less secure app access" temporarily
3. Check 2FA is enabled on Gmail
4. Verify SMTP settings in `.env`

### Issue: "CORS error - frontend can't reach backend"
**Solution:**
- Ensure backend is running on port 8000
- Check `FRONTEND_URL` in backend `.env`
- Verify Vite proxy config in `frontend/vite.config.js`

### Issue: "npm install fails"
**Solution:**
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules
rm -rf node_modules
rm package-lock.json

# Reinstall
npm install
```

---

## Verification Checklist

After setup, verify everything works:

### Backend
- [ ] Backend runs without errors
- [ ] http://localhost:8000/health returns `{"status": "healthy"}`
- [ ] http://localhost:8000/docs shows Swagger UI

### Frontend
- [ ] Frontend runs without errors
- [ ] http://localhost:5173 loads the landing page
- [ ] No console errors in browser DevTools

### Database
- [ ] MongoDB is running
- [ ] Can connect from MongoDB Compass
- [ ] `reachiq` database exists

### Authentication
- [ ] Can register new account
- [ ] Can login with credentials
- [ ] JWT token is stored in localStorage
- [ ] Can access dashboard after login

### Features
- [ ] Can add HR contacts
- [ ] Can search contacts
- [ ] Can compose email
- [ ] Can view analytics

---

## Development Tips

### Auto-reload
- **Backend**: Automatically reloads on file changes
- **Frontend**: Hot reload on file changes (HMR)

### Database Exploration
```bash
# Use MongoDB Compass GUI
# Or MongoDB Shell
mongo
> use reachiq
> db.users.find()
> db.hr_contacts.find()
```

### API Testing
```bash
# Use Postman, Insomnia, or curl

# Get auth token
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password"}'

# Use token in requests
curl -H "Authorization: Bearer <token>" \
  http://localhost:8000/api/auth/me
```

### View Logs
- **Backend logs**: Check terminal where `python -m app.main` runs
- **Frontend logs**: Check browser console (F12 → Console tab)
- **Database logs**: Check MongoDB logs if needed

---

## Production Deployment

After successful local testing:

### Deploy Backend
```bash
# Build Docker image
docker build -t reachiq-backend .

# Or deploy directly to:
# - Heroku
# - Railway
# - Render
# - AWS
# - Google Cloud
```

### Deploy Frontend
```bash
# Build
npm run build

# Deploy to:
# - Vercel (recommended)
# - Netlify
# - GitHub Pages
# - AWS S3
```

---

## Environment Variables Summary

### Backend (.env)
```env
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=reachiq
SECRET_KEY=your_secure_random_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_FROM_NAME=ReachIQ
FRONTEND_URL=http://localhost:5173
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
```

---

## Getting Help

### Resources
- Backend: See [backend/README.md](backend/README.md)
- Frontend: See [frontend/README.md](frontend/README.md)
- FastAPI Docs: https://fastapi.tiangolo.com/
- React Docs: https://react.dev/
- MongoDB Docs: https://docs.mongodb.com/

### Issues
- Open GitHub Issues: https://github.com/prince-up/Smart-outreach/issues
- Email Support: support@reachiq.io

---

## Next Steps After Setup

1. **Explore the App**
   - Register and login
   - Add test HR contacts
   - Create email campaigns
   - View analytics

2. **Customize**
   - Modify email templates
   - Adjust UI colors/styling
   - Configure email delays
   - Add more features

3. **Deploy**
   - Deploy backend to cloud
   - Deploy frontend to CDN
   - Configure production MongoDB
   - Set up monitoring

4. **Contribute**
   - Add new features
   - Fix bugs
   - Improve documentation
   - Share improvements

---

**Happy Coding! 🚀**

For more details, check the individual README files in `backend/` and `frontend/` directories.
