# Setup Guide for Krishi Sahayak

This guide will help you set up and run the Krishi Sahayak application on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **Node.js 16+** - [Download Node.js](https://nodejs.org/)
- **npm** (comes with Node.js)
- **Git** - [Download Git](https://git-scm.com/downloads)

## Step-by-Step Setup

### 1. Clone or Navigate to the Project

If you have the project in a repository:
```bash
git clone <repository-url>
cd krishi-sahayak
```

Or if you already have the project files, navigate to the project directory.

### 2. Backend Setup

#### 2.1 Navigate to Backend Directory
```bash
cd backend
```

#### 2.2 Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 2.3 Install Dependencies
```bash
pip install -r requirements.txt
```

#### 2.4 (Optional) Set Environment Variables

**Windows PowerShell:**
```powershell
$env:JWT_SECRET_KEY="your-secret-key-here"
$env:WEATHER_API_KEY="your-openweathermap-api-key"
```

**Windows Command Prompt:**
```cmd
set JWT_SECRET_KEY=your-secret-key-here
set WEATHER_API_KEY=your-openweathermap-api-key
```

**Linux/Mac:**
```bash
export JWT_SECRET_KEY="your-secret-key-here"
export WEATHER_API_KEY="your-openweathermap-api-key"
```

> **Note:** The JWT_SECRET_KEY is used for token encryption. Change it to a secure random string in production.
> 
> The WEATHER_API_KEY is optional. If not provided, the app will use mock weather data. Get your free API key from [OpenWeatherMap](https://openweathermap.org/api).

#### 2.5 Run the Backend Server
```bash
python app.py
```

The backend server will start on `http://localhost:5000`

You should see output like:
```
 * Running on http://127.0.0.1:5000
```

The database (`krishi_sahayak.db`) will be automatically created on first run.

### 3. Frontend Setup

Open a **new terminal window** (keep the backend running) and navigate to the frontend directory.

#### 3.1 Navigate to Frontend Directory
```bash
cd frontend
```

#### 3.2 Install Dependencies
```bash
npm install
```

This will install all required React packages and dependencies.

#### 3.3 Start the Development Server
```bash
npm run dev
```

The frontend will start on `http://localhost:3000`

You should see output like:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

### 4. Access the Application

1. Open your web browser
2. Navigate to `http://localhost:3000`
3. You should see the Krishi Sahayak homepage

### 5. First Steps

1. **Register a new account:**
   - Click "Register" in the navigation bar
   - Fill in your details (username, email, password, role, etc.)
   - Click "Register"

2. **Login:**
   - Use your credentials to login
   - You'll be redirected to the Dashboard

3. **Explore Features:**
   - **Dashboard**: View your overview
   - **Crop Advisory**: Create crop recommendations
   - **Marketplace**: Browse and list products
   - **Pest Detection**: Report pests and diseases
   - **Weather**: Check weather forecasts
   - **Community**: Connect with other farmers

## Troubleshooting

### Backend Issues

**Port 5000 already in use:**
- Change the port in `backend/app.py`: `app.run(debug=True, port=5001)`
- Update the proxy in `frontend/vite.config.js` to match the new port

**Database errors:**
- Delete `krishi_sahayak.db` and restart the server (database will be recreated)
- Ensure you have write permissions in the backend directory

**Module not found errors:**
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### Frontend Issues

**Port 3000 already in use:**
- Vite will automatically use the next available port
- Or change the port in `frontend/vite.config.js`

**Module not found errors:**
- Delete `node_modules` folder
- Reinstall: `npm install`

**API connection errors:**
- Ensure backend is running on port 5000
- Check browser console for CORS errors
- Verify proxy settings in `vite.config.js`

### General Issues

**CORS errors:**
- Backend has CORS enabled by default
- If issues persist, check `backend/app.py` for CORS configuration

**Authentication not working:**
- Check browser console for errors
- Verify JWT_SECRET_KEY is set (or using default)
- Clear browser localStorage and try again

## Development Tips

1. **Hot Reload**: Both frontend and backend support hot reload during development
2. **Database**: SQLite database file is in the `backend/` directory
3. **Logs**: Check terminal output for backend logs and browser console for frontend logs
4. **API Testing**: Use browser DevTools Network tab to inspect API calls

## Production Deployment

For production deployment:

1. Set secure `JWT_SECRET_KEY` environment variable
2. Set `FLASK_ENV=production` and `FLASK_DEBUG=False`
3. Build frontend: `npm run build` in frontend directory
4. Serve frontend build files with a web server (nginx, Apache, etc.)
5. Use a production WSGI server for Flask (gunicorn, uWSGI)
6. Use a production database (PostgreSQL, MySQL) instead of SQLite
7. Enable HTTPS
8. Set up proper CORS origins

## Need Help?

- Check the main [README.md](README.md) for more information
- Open an issue on GitHub for bugs or feature requests
- Review the code comments for implementation details

---

Happy farming! 🌾

