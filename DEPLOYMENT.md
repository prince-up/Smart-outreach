# 🌐 ReachIQ - Deployment & Production Guide

Complete guide for deploying ReachIQ to production.

---

## 📋 Pre-Deployment Checklist

- [ ] All tests passing
- [ ] No console errors in browser
- [ ] No server errors in logs
- [ ] Environment variables configured
- [ ] Database backup created
- [ ] SSL certificate ready (for HTTPS)
- [ ] Domain name registered
- [ ] Email service verified

---

## 🚀 Backend Deployment

### Option 1: Deploy to Heroku

```bash
# 1. Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# 2. Login to Heroku
heroku login

# 3. Create app
heroku create reachiq-api

# 4. Set environment variables
heroku config:set MONGODB_URL=your_mongodb_atlas_url
heroku config:set SECRET_KEY=your_secure_key
heroku config:set EMAIL_USERNAME=your_email@gmail.com
heroku config:set EMAIL_PASSWORD=your_app_password
heroku config:set FRONTEND_URL=https://reachiq.vercel.app

# 5. Create Procfile in backend root
echo "web: uvicorn app.main:app --host 0.0.0.0 --port $PORT" > Procfile

# 6. Deploy
git push heroku main

# 7. View logs
heroku logs --tail
```

### Option 2: Deploy to Railway

```bash
# 1. Go to https://railway.app
# 2. Sign up and connect GitHub
# 3. Create new project
# 4. Select "Deploy from GitHub repo"
# 5. Connect Smart-outreach repository
# 6. Add MongoDB plugin
# 7. Configure environment variables in dashboard
# 8. Railway auto-deploys on push to main
```

### Option 3: Deploy to AWS EC2

```bash
# 1. Launch EC2 instance (Ubuntu 20.04)

# 2. SSH into instance
ssh -i your_key.pem ubuntu@your_instance_ip

# 3. Install Python and dependencies
sudo apt update
sudo apt install python3-pip python3-venv

# 4. Clone repository
git clone https://github.com/prince-up/Smart-outreach.git
cd Smart-outreach/backend

# 5. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 6. Install requirements
pip install -r requirements.txt

# 7. Create .env file
sudo nano .env
# Configure all variables

# 8. Install Gunicorn (production server)
pip install gunicorn

# 9. Create systemd service file
sudo nano /etc/systemd/system/reachiq.service
```

Create systemd service file content:
```ini
[Unit]
Description=ReachIQ API
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/Smart-outreach/backend
Environment="PATH=/home/ubuntu/Smart-outreach/backend/venv/bin"
ExecStart=/home/ubuntu/Smart-outreach/backend/venv/bin/gunicorn -w 4 -b 0.0.0.0:8000 app.main:app

[Install]
WantedBy=multi-user.target
```

```bash
# 10. Start service
sudo systemctl start reachiq
sudo systemctl enable reachiq

# 11. Install and configure Nginx as reverse proxy
sudo apt install nginx
sudo nano /etc/nginx/sites-available/reachiq
```

Nginx config:
```nginx
server {
    listen 80;
    server_name your_domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# 12. Enable Nginx site
sudo ln -s /etc/nginx/sites-available/reachiq /etc/nginx/sites-enabled/

# 13. Test Nginx configuration
sudo nginx -t

# 14. Start Nginx
sudo systemctl start nginx
sudo systemctl enable nginx

# 15. Install SSL certificate (Let's Encrypt)
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your_domain.com
```

---

## 🎨 Frontend Deployment

### Option 1: Deploy to Vercel (Recommended)

```bash
# 1. Install Vercel CLI
npm install -g vercel

# 2. Navigate to frontend
cd frontend

# 3. Deploy
vercel

# 4. Configure environment variables in Vercel dashboard
# Add: VITE_API_URL=https://api.your-domain.com

# 5. Vercel auto-deploys on push to main
```

### Option 2: Deploy to Netlify

```bash
# 1. Build the project
cd frontend
npm run build

# 2. Go to https://netlify.app
# 3. Sign up and connect GitHub
# 4. Create new site from git
# 5. Select Smart-outreach repository
# 6. Set build command: npm run build
# 7. Set publish directory: dist
# 8. Add environment variables
# 9. Netlify auto-deploys
```

### Option 3: Deploy to AWS S3 + CloudFront

```bash
# 1. Build the project
cd frontend
npm run build

# 2. Create S3 bucket
aws s3 mb s3://reachiq-frontend --region us-east-1

# 3. Upload build files
aws s3 sync dist/ s3://reachiq-frontend/

# 4. Configure CloudFront distribution
# 5. Set up custom domain
# 6. Configure HTTPS/SSL

# 7. Set up CI/CD for auto-deployment
# Use GitHub Actions
```

---

## 🗄️ Database Deployment

### MongoDB Atlas Setup (Recommended for Production)

```
1. Go to https://www.mongodb.com/cloud/atlas
2. Create account
3. Create organization and project
4. Create cluster:
   - Provider: AWS
   - Region: Choose closest to users
   - Cluster tier: M5 (shared) or higher
   
5. Create database user:
   - Username: reachiq
   - Password: Generate strong password
   
6. Whitelist IP addresses:
   - Add backend server IP
   - Add 0.0.0.0/0 for all (less secure)
   
7. Get connection string:
   - mongodb+srv://reachiq:<password>@cluster.mongodb.net/reachiq?retryWrites=true&w=majority
   
8. Add to backend .env:
   - MONGODB_URL=connection_string_here
```

### Backup & Recovery

```bash
# Backup MongoDB
mongodump --uri="mongodb+srv://user:password@cluster.mongodb.net/reachiq" --out=./backup

# Restore MongoDB
mongorestore --uri="mongodb+srv://user:password@cluster.mongodb.net/reachiq" ./backup

# Automate backups (cron job)
0 2 * * * /path/to/backup-script.sh
```

---

## 📧 Email Service Configuration

### Gmail SMTP (Already Configured)
- Works out of the box
- Limited to 500 emails/day
- Suitable for development

### SendGrid Integration (For Production)

```python
# backend/app/utils/email_service.py

# Install: pip install sendgrid

import sendgrid
from sendgrid.helpers.mail import Mail

class SendGridEmailService:
    def __init__(self):
        self.sg = sendgrid.SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
    
    async def send_email(self, to_email, subject, body):
        message = Mail(
            from_email='noreply@reachiq.io',
            to_emails=to_email,
            subject=subject,
            html_content=body
        )
        try:
            response = self.sg.send(message)
            return True, "Email sent"
        except Exception as e:
            return False, str(e)
```

### AWS SES Integration

```python
# Install: pip install boto3

import boto3

class AWSEmailService:
    def __init__(self):
        self.ses = boto3.client(
            'ses',
            region_name='us-east-1',
            aws_access_key_id=os.environ.get('AWS_ACCESS_KEY'),
            aws_secret_access_key=os.environ.get('AWS_SECRET_KEY')
        )
    
    async def send_email(self, to_email, subject, body):
        try:
            response = self.ses.send_email(
                Source='noreply@reachiq.io',
                Destination={'ToAddresses': [to_email]},
                Message={
                    'Subject': {'Data': subject},
                    'Body': {'Html': {'Data': body}}
                }
            )
            return True, "Email sent"
        except Exception as e:
            return False, str(e)
```

---

## 🔐 Security Checklist

### Backend Security
- [ ] SECRET_KEY is strong and random
- [ ] HTTPS/TLS enabled
- [ ] CORS properly configured
- [ ] Input validation enabled
- [ ] Rate limiting configured
- [ ] Database backups scheduled
- [ ] Error messages don't expose sensitive info
- [ ] Admin panel secured
- [ ] Dependencies updated
- [ ] Security headers configured

### Frontend Security
- [ ] HTTPS enabled
- [ ] CSP headers configured
- [ ] XSS protection enabled
- [ ] CSRF tokens used
- [ ] Sensitive data not in localStorage
- [ ] API calls use HTTPS
- [ ] Secrets not exposed in code

### Database Security
- [ ] Strong password for DB user
- [ ] IP whitelist configured
- [ ] Backups encrypted
- [ ] Access logs enabled
- [ ] Regular security audits

---

## 📊 Monitoring & Logging

### Backend Monitoring

```bash
# Install PM2 (Process Manager)
npm install -g pm2

# Start with PM2
pm2 start "python -m app.main" --name reachiq-api --interpreter python

# Monitor
pm2 monit

# View logs
pm2 logs reachiq-api
```

### Log Management

```python
# backend/app/main.py - Add Sentry for error tracking

import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration

sentry_sdk.init(
    dsn="your_sentry_dsn",
    integrations=[FastApiIntegration()],
    traces_sample_rate=0.1
)
```

### Analytics

```
1. Add Google Analytics to frontend
2. Add NewRelic or DataDog for backend monitoring
3. Set up CloudWatch for AWS resources
4. Configure MongoDB Atlas alerts
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions Workflow

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy ReachIQ

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      
      - name: Run tests
        run: cd backend && pytest

  deploy-backend:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Deploy to Heroku
        env:
          HEROKU_API_KEY: ${{ secrets.HEROKU_API_KEY }}
        run: |
          git push https://heroku:$HEROKU_API_KEY@git.heroku.com/reachiq-api.git main

  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Deploy to Vercel
        env:
          VERCEL_TOKEN: ${{ secrets.VERCEL_TOKEN }}
        run: |
          cd frontend
          npm install -g vercel
          vercel --token $VERCEL_TOKEN --prod
```

---

## 📈 Performance Optimization

### Backend
```python
# Add caching
from functools import lru_cache

@lru_cache(maxsize=128)
def get_templates():
    # Cached result
    pass

# Add pagination
# Implement database indexing
# Use async/await for I/O operations
```

### Frontend
```javascript
// Lazy load routes
const Dashboard = lazy(() => import('./pages/Dashboard'));

// Memoize components
export const ContactCard = memo(({ contact }) => {...});

// Optimize images
<img src="image.jpg" loading="lazy" />
```

### Database
```javascript
// Create indexes
db.hr_contacts.createIndex({ "user_id": 1 })
db.email_logs.createIndex({ "user_id": 1, "created_at": -1 })

// Archive old logs
db.email_logs.deleteMany({ created_at: { $lt: ISODate("2023-01-01") } })
```

---

## 🆘 Troubleshooting Production

### Backend Issues
```bash
# Check logs
heroku logs --tail
journalctl -u reachiq -f

# Restart service
systemctl restart reachiq

# Check database connection
mongosh "mongodb+srv://..."

# Monitor CPU/Memory
top
htop
```

### Frontend Issues
```bash
# Check browser console
# Check Network tab for API calls
# Verify environment variables
# Check build output

# Rebuild and redeploy
npm run build
vercel --prod
```

### Email Issues
```bash
# Test SMTP connection
python -m smtplib
# Type: ehlo gmail.com
# Type: quit

# Check email logs
db.email_logs.find({ status: "failed" }).limit(10)

# Verify credentials
env | grep EMAIL
```

---

## 📞 Support Contacts

- **Email**: support@reachiq.io
- **GitHub Issues**: https://github.com/prince-up/Smart-outreach/issues
- **Discord**: [Join Community]
- **Twitter**: @reachiq_io

---

**Happy Deploying! 🎉**
