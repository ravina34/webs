# 🌱 Krishi Sahayak – Smart Crop Advisory System for Small and Marginal Farmers  

[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)  
[![Made with React](https://img.shields.io/badge/Frontend-React-blue.svg)](https://reactjs.org/)  
[![Backend Flask](https://img.shields.io/badge/Backend-Flask-brightgreen.svg)](https://flask.palletsprojects.com/)  
[![Database SQLite3](https://img.shields.io/badge/Database-SQLite3-orange.svg)](https://www.sqlite.org/)  
[![Made in India](https://img.shields.io/badge/Made%20with%20❤️%20in-India-orange.svg)](https://india.gov.in/)  

---

Krishi Sahayak is an **AI-powered web application** that provides farmers with **personalized crop advisory, soil health insights, weather forecasts, pest/disease alerts, and marketplace access.**  
It aims to **empower small & marginal farmers** (who form 86% of India's farming community) with localized, easy-to-use, multilingual technology.  

---

## 🚜 Problem Statement

- **86% of Indian farmers are small/marginal** (NABARD 2022)  
- Farmers rely on **guesswork/local advice → low yield & high costs**  
- **Overuse of chemicals → soil degradation & environmental harm**  
- **Limited market access, digital barriers, and language issues**  
- Lack of **personalized, AI-driven advisory tools**  

---

## 💡 Solution

A **multilingual, AI-powered web application** that offers:  
- ✅ Personalized crop & soil advisory (AI/ML-driven)  
- ✅ Pest & disease detection via **image uploads**  
- ✅ Real-time **weather & market alerts**  
- ✅ Marketplace for inputs (seeds, fertilizers) & selling produce  
- ✅ Voice support for low-literate farmers (future scope)
- ✅ Digital payments & logistics integration (future scope)
- ✅ Community forums for farmer learning & expert support  

---

## 🌾 Expected Impact

- 📈 **20–30% higher yield** through scientific advisory  
- 💰 Reduced input costs (fertilizer, pesticide, water)  
- 🛒 Better income via direct market access & fair pricing  
- 🌍 Sustainable practices: soil & water conservation, reduced chemical overuse  
- 🧑‍🌾 Empowered small & marginal farmers with localized tech  

---

## 🏗️ Architecture

### Tech Stack  
- **Frontend:** React (with Vite)  
- **Backend:** Flask (Python)  
- **Database:** SQLite3  
- **Authentication:** JWT (JSON Web Tokens)  
- **Integrations:**  
  - OpenWeatherMap API (weather data)  
  - Future: Agmarknet (market prices)  
  - Future: Soil Health Card DB (fertilizer guidance)  

---

## 📁 Project Structure  

```
krishi-sahayak/
├── backend/
│   ├── app.py              # Flask application
│   ├── requirements.txt    # Python dependencies
│   └── krishi_sahayak.db  # SQLite database (auto-generated)
├── frontend/
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── context/        # React context (Auth)
│   │   ├── services/       # API services
│   │   ├── App.jsx         # Main app component
│   │   └── main.jsx        # Entry point
│   ├── package.json        # Node dependencies
│   ├── vite.config.js      # Vite configuration
│   └── index.html          # HTML template
└── README.md               # This file
```

---

## 🧑‍💻 Installation & Setup  

### Prerequisites  
- Python 3.8+  
- Node.js 16+ and npm  
- Git  

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install Python dependencies:
```bash
pip install -r requirements.txt
```

4. Set environment variables (optional):
```bash
# For Windows PowerShell
$env:JWT_SECRET_KEY="your-secret-key-here"
$env:WEATHER_API_KEY="your-openweathermap-api-key"  # Optional

# For Linux/Mac
export JWT_SECRET_KEY="your-secret-key-here"
export WEATHER_API_KEY="your-openweathermap-api-key"  # Optional
```

5. Run the Flask server:
```bash
python app.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:3000`

---

## 📊 Features by User Role

### 👨‍🌾 Farmers

- Get personalized crop & fertilizer recommendations
- Receive pest/disease alerts (via image uploads)
- Access local market prices & weather updates
- Buy/sell produce in-app marketplace
- Participate in community forums

### 🏛️ Government/NGOs

- Monitor advisory usage & adoption
- Promote sustainable farming practices
- Provide subsidies and schemes digitally (future scope)

### 📈 Agri-Tech Startups & Buyers

- Access farmer marketplace
- Integrate advisory APIs for scaling services (future scope)

---

## 🔐 Security Features

- Role-based access control
- Secure authentication (JWT tokens)
- Password hashing (Werkzeug)
- CORS enabled for frontend-backend communication
- Privacy protection for farmer data

---

## 🚀 Usage

1. **Register/Login**: Create an account or login with existing credentials
2. **Dashboard**: View your farming overview and quick actions
3. **Crop Advisory**: Select a crop and create personalized advisories
4. **Marketplace**: Browse and list products (seeds, fertilizers, produce)
5. **Pest Detection**: Report pests and diseases for treatment recommendations
6. **Weather**: Check weather forecasts for your location
7. **Community**: Connect with other farmers and share knowledge

---

## 📈 Roadmap

- [ ] Mobile app enhancement with voice assistant
- [ ] Offline & SMS-enabled features
- [ ] IoT sensor integration (soil & weather monitoring)
- [ ] AI accuracy improvement with larger datasets
- [ ] Advanced analytics & agri-insurance integration
- [ ] Multilingual chatbot for farmer support
- [ ] Image upload for pest detection
- [ ] Payment gateway integration
- [ ] Real-time notifications

---

## 📊 Business Model & Revenue Streams

- **Subscription**: AI crop advisory & weather alerts
- **Marketplace**: Commission on inputs/produce trade
- **B2B Services**: API/data licensing for agri-tech startups
- **Long-term**: Predictive analytics → agri-insurance, carbon credits, ESG initiatives

---

## 🤝 Contributing

Contributions are welcome!

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -m 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License – feel free to use and modify it.

---

## 🙏 Acknowledgments

- NABARD (2022) – Report on Indian farmers
- ICAR (2021) – ICT-based advisories increasing yield
- World Bank & FAO – Agricultural insights & sustainability
- OpenWeatherMap, TensorFlow, Flask, React communities

---

## 📞 Support

For issues, questions, or contributions, please open an issue on GitHub.

---

✨ **Krishi Sahayak – Empowering farmers with AI-driven smart agriculture solutions.**

