# Event Schedule Prediction 📅

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-%23000.svg?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)

A machine learning-driven system designed to predict optimal event dates and times based on logistical and environmental parameters. This project includes data analysis, model training, and a Flask API for real-time predictions.

---

## 🚀 Features

- **Automated Date Prediction**: Predicts Year, Month, Day, Hour, and Minute for events based on input data.
- **Comprehensive Data Analysis**: Includes exploratory data analysis (EDA) and visualization notebooks.
- **Random Forest Core**: Leverages a robust ensemble learning model for high accuracy.
- **RESTful API**: Easy-to-integrate Flask endpoint for production deployments.
- **Logistical Awareness**: Factors in budget, attendees, location, duration, setup time, and purpose.

---

## 🛠 Tech Stack

- **Language**: Python
- **Libraries**: Pandas, NumPy, Scikit-learn, Joblib
- **Visualization**: Matplotlib, Seaborn
- **API Framework**: Flask
- **Environment**: Jupyter Notebooks

---

## 📁 Project Structure

```text
├── data/
│   └── event_schedule_dataset.csv     # Training dataset
├── deploy/
│   └── api.py                         # Flask API implementation
├── event organize/                    # Documentation and assets
│   ├── api/                           # API screenshots
│   └── model/                         # Performance & EDA plots
├── model1.ipynb                       # Initial model training
├── model2.ipynb                       # Refined model training
├── event_date_prediction_model.pkl    # Serialized trained model
└── requirements.txt                   # Dependency list
```

---

## ⚙️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/MahmouddSalama/event-schedule-prediction.git
   cd event-schedule-prediction
   ```

2. **Set up a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 📖 Usage

### Running the API
To start the prediction service:
```bash
python deploy/api.py
```
The API will be available at `http://127.0.0.1:5000`.

### API Endpoint: `/predict` [POST]
Send form data with the following fields:
`Event_ID`, `Event_Type`, `Budget`, `Number_of_Attendees`, `Event_Location`, `Event_Duration`, `Setup_Time`, `Event_Purpose`, `Catering_Required`, `Tech_Requirements`, `Audience_Type`, `Season`, `Previous_Event_Time`, `Venue_Size`.

### Data Exploration
Open the Jupyter notebooks to view the training process and data analysis:
```bash
jupyter notebook model2.ipynb
```

---

## 📊 Visual Documentation

### Model Performance & EDA
| Data Preprocessing | Model Accuracy |
|:---:|:---:|
| ![Preprocessing](event%20organize/model/data%20preprocessing.png) | ![Accuracy](event%20organize/model/model%20accuracy.png) |

| Event Type Distribution | Budget Histogram |
|:---:|:---:|
| ![Types](event%20organize/model/data%20viisulization%201%20.png) | ![Budget](event%20organize/model/data%20viisulization%202.png) |

### API Demo
![API Endpoint](event%20organize/api/api%20endpoint.png)

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👨‍💻 Author

**Mahmoud Salama**  
- GitHub: [@MahmouddSalama](https://github.com/MahmouddSalama)
