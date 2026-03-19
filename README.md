# Student Grade Classification System

A machine learning-powered web application that predicts student grades based on performance in five computer science subjects using a Random Forest classifier.

## 🎯 Overview

This Flask-based web application uses machine learning to classify student grades (A, B, C, D, F) based on scores from five key subjects:
- Machine Learning
- Compiler Design
- FLAT (Formal Languages and Automata Theory)
- CNS (Computer Networks and Security)
- Artificial Intelligence

The system generates synthetic training data, trains a Random Forest model, and provides a user-friendly web interface for grade prediction.

## ✨ Features

- **Machine Learning Prediction**: Utilizes Random Forest algorithm for accurate grade classification
- **Web Interface**: Clean, responsive UI built with Flask and HTML/CSS
- **Real-time Validation**: Client-side and server-side input validation (0-100 range)
- **Model Accuracy Display**: Shows current model accuracy on the interface
- **Responsive Design**: Modern gradient background with glassmorphism effects

## 🛠️ Technologies Used

- **Backend**: Python Flask
- **Machine Learning**: scikit-learn (Random Forest Classifier)
- **Data Processing**: pandas, numpy
- **Frontend**: HTML5, CSS3
- **Styling**: Custom CSS with gradients and backdrop filters

## 📋 Prerequisites

- Python 3.7+
- pip (Python package manager)

## 🚀 Installation

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd path/to/SUBJECTSS
   ```

2. **Install required packages**:
   ```bash
   pip install flask pandas numpy scikit-learn joblib
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to `http://127.0.0.1:5000/`

## 📖 Usage

1. **Home Page**: Enter scores (0-100) for each of the five subjects
2. **Submit**: Click the "Predict Grade" button
3. **Results**: View your predicted grade, average score, and model accuracy

### Input Validation
- Scores must be between 0 and 100
- All fields are required
- Invalid inputs will show error messages

## 🔧 How It Works

1. **Data Generation**: Creates synthetic dataset with 500 student records
2. **Model Training**: Trains Random Forest classifier on the generated data
3. **Grade Classification**: Based on average score:
   - A: ≥90
   - B: 80-89
   - C: 70-79
   - D: 60-69
   - F: <60

4. **Web Application**: Provides interface for real-time predictions

## 📁 Project Structure

```
SUBJECTSS/
├── app.py                 # Main Flask application
├── model.pkl             # Trained ML model (generated)
├── static/
│   └── style.css         # CSS styling
├── templates/
│   ├── index.html        # Home page template
│   └── dashboard.html    # Results page template
└── README.md             # This file
```

## 🎨 UI Features

- Gradient background (red theme)
- Glassmorphism card effects
- Responsive input grid
- Smooth transitions and hover effects
- Mobile-friendly design

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👥 Authors

- Developed as a machine learning demonstration project

## 🙏 Acknowledgments

- Built with Flask web framework
- Machine learning powered by scikit-learn
- UI design inspired by modern web trends