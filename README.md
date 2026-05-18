	Description
Pregnancies	Number of pregnancies
Glucose	Plasma glucose concentration
BloodPressure	Diastolic blood pressure
SkinThickness	Triceps skin fold thickness
Insulin	2-Hour serum insulin
BMI	Body mass index
DiabetesPedigreeFunction	Diabetes pedigree function
Age	Age of patient
Outcome	Target variable (0 = No Diabetes, 1 = Diabetes)
🛠 Technologies Used
Python
Pandas
NumPy
Scikit-learn
Matplotlib
Seaborn
📦 Installation

Clone the repository:

git clone https://github.com/your-username/diabetes-logistic-regression.git
cd diabetes-logistic-regression

Install dependencies:

pip install -r requirements.txt
▶️ Usage

Run the notebook or Python script:

python main.py

or open:

jupyter notebook
🧠 Model Used
Logistic Regression

Logistic Regression is a supervised machine learning algorithm used for binary classification problems.

The model was trained using:

Train/Test Split
Feature Scaling
Logistic Regression Classifier
📊 Model Evaluation

Evaluation metrics used:

Accuracy Score
Confusion Matrix
Classification Report

Example output:

Accuracy: 78%
📈 Future Improvements
Hyperparameter tuning
Try advanced models (Random Forest, XGBoost)
Deploy with Flask or FastAPI
Build a frontend UI
📁 Project Structure
diabetes-logistic-regression/
│
├── data/
│   └── diabetes.csv
├── notebooks/
│   └── diabetes_prediction.ipynb
├── models/
│   └── logistic_model.pkl
├── main.py
├── requirements.txt
└── README.md
🤝 Contributing

Contributions are welcome.

Fork the repository
Create a new branch
Commit your changes
Open a Pull Request
📜 License

This project is licensed under the MIT License.

👨‍💻 Author

Rasul Ibrahimov

