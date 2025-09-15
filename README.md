# SmartScore - IPL Final Score Predictor

A deep learning-powered web application that predicts final scores for IPL cricket matches using LSTM neural networks.

## Features

- 🎯 Accurate score prediction based on match situation
- 🎨 Interactive and responsive UI with IPL theme
- ⚡ Real-time predictions using a pre-trained LSTM model
- 📊 Visual representation of predictions
- 🎬 Animated intro sequence

## Tech Stack

### Frontend
- React.js
- Tailwind CSS
- Framer Motion (for animations)
- Axios (for API calls)

### Backend
- Python
- Flask
- TensorFlow/Keras
- Scikit-learn
- Pandas
- NumPy

## Getting Started

### Prerequisites

- Node.js (v14 or higher)
- Python (3.8 or higher)
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd SmartScore
   ```

2. **Set up the Backend**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up the Frontend**
   ```bash
   cd ../frontend
   npm install
   ```

### Running the Application

1. **Start the Backend Server**
   ```bash
   cd backend
   python app.py
   ```
   The backend server will start on `http://localhost:5000`

2. **Start the Frontend Development Server**
   ```bash
   cd ../frontend
   npm start
   ```
   The frontend will be available at `http://localhost:3000`

## Project Structure

```
SmartScore/
├── backend/
│   ├── app.py              # Flask application
│   ├── requirements.txt    # Python dependencies
│   ├── data/              # Dataset storage
│   ├── models/            # Trained models
│   └── utils/             # Utility functions
└── frontend/
    ├── public/            # Static files
    └── src/
        ├── components/    # React components
        │   ├── IntroPage.jsx
        │   └── Dashboard.jsx
        ├── App.js         # Main App component
        ├── index.js       # Entry point
        └── index.css      # Global styles
```

## Usage

1. Open the application in your web browser
2. Watch the animated intro sequence
3. Click "Start Prediction" to proceed to the dashboard
4. Fill in the match details:
   - Select the batting and bowling teams
   - Choose the venue
   - Enter the current match situation (overs, score, wickets)
   - Select toss winner and decision
5. Click "Predict Score" to see the predicted final score

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Integrate live match data
- [ ] Add ball-by-ball prediction
- [ ] Include weather and pitch conditions
- [ ] Add player statistics and impact
- [ ] Implement user accounts to save predictions

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- IPL dataset providers
- Open-source libraries used in this project
- Cricket enthusiasts for inspiration
