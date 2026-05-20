# ReachIQ Frontend

Modern React + Vite frontend for the AI-powered HR outreach platform.

## Project Structure

```
frontend/
├── src/
│   ├── components/      # Reusable React components
│   ├── pages/           # Page components (Dashboard, Login, etc)
│   ├── services/        # API client & HTTP utilities
│   ├── context/         # React context (Auth, etc)
│   ├── hooks/           # Custom React hooks
│   ├── styles/          # CSS & Tailwind styles
│   ├── assets/          # Images, icons, etc
│   ├── App.jsx          # Main app component
│   └── main.jsx         # Entry point
├── public/              # Static files
├── package.json         # Dependencies
├── vite.config.js       # Vite configuration
├── tailwind.config.js   # Tailwind CSS config
└── index.html           # HTML entry point
```

## Setup Instructions

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Start Development Server

```bash
npm run dev
```

Frontend will start at: `http://localhost:5173`

### 3. Build for Production

```bash
npm run build
```

Output will be in `dist/` folder.

## Key Features Implemented

### 🔐 Authentication
- User registration & login
- JWT token management
- Protected routes
- Auto-logout on token expiry

### 📊 Dashboard
- Email statistics overview
- Success rate tracking
- Activity charts
- Quick actions

### 👥 Contact Management
- View all HR contacts
- Add new contacts
- Search & filter contacts
- Delete contacts
- CSV bulk import

### ✉️ Email Composer
- Template selection
- AI email generation
- Contact multi-select
- Real-time preview
- Bulk sending queue

### 📈 Analytics
- Email delivery stats
- Success/failure tracking
- Daily activity charts
- Company-wise breakdown

### ⚙️ Settings
- User profile management
- Preferences
- Email delay configuration

## Component Hierarchy

```
App
├── AuthContext (Authentication state)
├── Router
│   ├── Landing (public)
│   ├── Login (public)
│   ├── Register (public)
│   └── Protected Routes
│       ├── Dashboard
│       │   └── MainLayout
│       │       ├── Sidebar
│       │       └── Dashboard Content
│       ├── Contacts
│       │   └── MainLayout
│       │       ├── Sidebar
│       │       └── Contacts Content
│       └── Compose
│           └── MainLayout
│               ├── Sidebar
│               └── Compose Content
└── Toaster (notifications)
```

## Styling

The project uses **Tailwind CSS** with a custom dark theme:

### Color Scheme
- Primary: Blue (`#3B82F6`)
- Secondary: Purple (`#8B5CF6`)
- Dark Background: `#0F172A`
- Card Background: `#1E293B`
- Borders: `#334155`

### Custom Classes

```css
/* Gradient text */
.gradient-text {
  background: linear-gradient(135deg, #3B82F6, #8B5CF6);
  -webkit-background-clip: text;
}

/* Dark card */
.card-dark {
  background: #1e293b;
  border: 1px solid #334155;
}

/* Primary button */
.btn-primary {
  @apply px-4 py-2 bg-blue-600 hover:bg-blue-700 rounded-lg;
}

/* Input styling */
.input-dark {
  @apply bg-slate-800 border border-slate-700 rounded-lg px-4 py-2;
}
```

## API Integration

All API calls go through the centralized API client in `src/services/api.js`:

```javascript
// Authentication
authAPI.register(data)
authAPI.login(data)
authAPI.getMe()
authAPI.logout()

// Users
userAPI.getProfile()
userAPI.updateProfile(data)
userAPI.getSettings()
userAPI.updateSettings(data)

// Contacts
contactAPI.getAll(skip, limit)
contactAPI.get(id)
contactAPI.create(data)
contactAPI.update(id, data)
contactAPI.delete(id)
contactAPI.search(query)
contactAPI.uploadCSV(file)

// Emails
emailAPI.send(data)
emailAPI.getLogs(skip, limit)
emailAPI.getAnalytics()
emailAPI.getDefaultTemplates()
emailAPI.generateEmail(data)
```

## Authentication Flow

1. **Registration/Login** → Get JWT token
2. **Store Token** → `localStorage`
3. **API Requests** → Attach token in `Authorization` header
4. **Token Validation** → Middleware checks token
5. **Auto-logout** → On `401` response, clear token and redirect to login

## State Management

The app uses React Context for global state:

```javascript
// AuthContext
{
  user: { id, username, email, profile },
  isLoading: boolean,
  login: (userData, token) => void,
  logout: () => void
}
```

## Responsive Design

The app is fully responsive with breakpoints:

- `sm`: 640px
- `md`: 768px
- `lg`: 1024px
- `xl`: 1280px

Mobile-specific features:
- Hamburger menu for sidebar navigation
- Touch-friendly buttons & inputs
- Optimized card layouts
- Vertical scrolling on tables

## Dependencies

| Package | Purpose |
|---------|---------|
| react | UI framework |
| react-dom | DOM rendering |
| react-router-dom | Client-side routing |
| axios | HTTP client |
| lucide-react | Icon library |
| chart.js | Charts library |
| react-chartjs-2 | React chart component |
| react-hot-toast | Toast notifications |
| tailwindcss | CSS framework |

## Performance Optimizations

1. **Code Splitting**: Routes are lazy loaded
2. **Image Optimization**: Use responsive images
3. **Caching**: API responses are cached where appropriate
4. **Memoization**: Components are memoized to prevent re-renders
5. **CSS Minification**: Tailwind auto-purges unused styles

## Environment Variables

Create `.env` file in frontend root:

```env
VITE_API_URL=http://localhost:8000/api
```

Access in code:
```javascript
const apiUrl = import.meta.env.VITE_API_URL;
```

## Development Workflow

1. **Start Backend**: `python -m app.main` (terminal 1)
2. **Start Frontend**: `npm run dev` (terminal 2)
3. **Open Browser**: `http://localhost:5173`
4. **Make Changes**: Hot reload automatically
5. **Test Features**: Use the UI to test

## Building for Production

```bash
# Build
npm run build

# Preview build locally
npm run preview

# Deploy to hosting service
# (Vercel, Netlify, GitHub Pages, etc)
```

## Common Issues & Solutions

### **API Connection Error**
- Ensure backend is running on `http://localhost:8000`
- Check Vite proxy config in `vite.config.js`
- Verify CORS settings in backend

### **Token Expiry Issues**
- Backend: Check `ACCESS_TOKEN_EXPIRE_MINUTES`
- Frontend: Auto-refresh token before expiry
- Clear localStorage if stuck in logged-out state

### **Styling Issues**
- Rebuild Tailwind: `npm run build`
- Clear cache: Delete `.next/` or `dist/`
- Check tailwind.config.js content paths

### **Hot Reload Not Working**
- Restart dev server: `npm run dev`
- Check Vite version: `npm list vite`
- Ensure HMR is enabled in vite.config.js

## Best Practices

1. **Component Structure**
   - Keep components small and focused
   - Use meaningful component names
   - Extract reusable components

2. **State Management**
   - Use context for global state
   - Use hooks for local state
   - Avoid prop drilling

3. **Styling**
   - Use Tailwind classes first
   - Extract complex styles to CSS files
   - Maintain consistent spacing

4. **API Calls**
   - Use centralized API client
   - Handle errors gracefully
   - Show loading states

5. **Performance**
   - Lazy load routes
   - Memoize components
   - Optimize images

## Deployment

### Vercel (Recommended)
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

### Netlify
```bash
# Build
npm run build

# Drag & drop 'dist' folder to Netlify
```

### Traditional Hosting
```bash
# Build
npm run build

# Upload 'dist' folder to server
# Configure server to route all requests to index.html
```

## Support & Contribution

For issues or improvements, please create an issue or pull request.

## License

MIT License
