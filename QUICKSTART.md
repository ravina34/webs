# Quick Start Guide

Get Krishi Sahayak running in 5 minutes!

## Prerequisites Check

```bash
python --version  # Should be 3.8+
node --version    # Should be 16+
npm --version
```

## Quick Setup

### 1. Backend (Terminal 1)

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

✅ Backend running on http://localhost:5000

### 2. Frontend (Terminal 2)

```bash
cd frontend
npm install
npm run dev
```

✅ Frontend running on http://localhost:3000

### 3. Open Browser

Navigate to: **http://localhost:3000**

## First User

1. Click **Register**
2. Fill in details:
   - Username: `farmer1`
   - Email: `farmer@example.com`
   - Password: `password123`
   - Role: `Farmer`
3. Click **Register**
4. You're in! Explore the Dashboard

## Default Crops

The database comes pre-loaded with:
- Wheat (गेहूं)
- Rice (चावल)
- Cotton (कपास)
- Sugarcane (गन्ना)
- Mustard (सरसों)
- Potato (आलू)

## Features to Try

1. **Crop Advisory**: Create advisories for your crops
2. **Marketplace**: List or buy products
3. **Weather**: Check weather for your location
4. **Community**: Post questions and share tips
5. **Pest Detection**: Report pests and diseases

## Troubleshooting

**Backend won't start?**
- Check if port 5000 is available
- Ensure Python dependencies are installed

**Frontend won't start?**
- Run `npm install` again
- Check if port 3000 is available

**Can't connect to API?**
- Ensure backend is running
- Check browser console for errors

---

For detailed setup, see [SETUP.md](SETUP.md)

