🏦 Mini Banking System (with Streamlit UI)
This project is a simple banking application built with Python + Streamlit, featuring persistent data storage via JSON. Users can create bank accounts, deposit/withdraw money, update profile details, and delete accounts through an interactive web UI.


🚀 Features
Create new bank accounts with auto-generated account number
Deposit and withdraw safely with validation
View account details securely
Update profile details (name, email, PIN)
Delete account with confirmation
Persistent storage using data.json
Clean separation of business logic (bank.py) and UI (app.py)
Simple and intuitive Streamlit interface


📦 Project Structure
banking-system/
│
├── bank.py        # Core banking logic (no UI)
├── app.py         # Streamlit frontend UI
├── data.json      # User data storage (auto-created)
└── README.md      # Project documentation


🛠️ Tech Stack
Component	Technology
Frontend	Streamlit
Backend	Python (OOP)
Storage	JSON file
UI Input	Streamlit forms/widgets


🔧 Setup & Installation
1. Clone the Repository
  git clone <your-repo-url>
  cd banking-system

2. Create Virtual Environment (optional but recommended)
  python -m venv venv
  source venv/bin/activate      # Linux/Mac
  venv\Scripts\activate         # Windows

3. Install Dependencies
  pip install streamlit

▶️ Running the Application
Start the Streamlit app using:
  streamlit run app.py

Then open the URL shown in your terminal (usually http://localhost:8501).


🧩 How It Works
Backend Logic (Main.py)
Stores user data in data.json
Handles validations (age, deposit limits, balances, PIN)
Generates unique account numbers
Performs CRUD operations on account data
Frontend UI (app.py)
Provides sidebar menu
Collects user inputs via Streamlit widgets
Calls backend functions
Shows success/error messages


📁 Data Storage Format
Data is stored in JSON like this:
[
  {
    "name": "Alice",
    "age": 21,
    "email": "alice@example.com",
    "pin": 1234,
    "accNo": "aB1!X2",
    "balance": 5000
  }
]


🔐 Validations & Rules
Age must be ≥ 18
PIN must be 4 digits
Deposit must be 1 to 10000
Withdraw only if sufficient balance
Account lookup requires PIN + Account No


🧱 Future Enhancements (Optional)
You may add:
Transaction history
Admin dashboard
OTP authentication
MySQL/PostgreSQL DB
Dark/light mode UI
User login system
Docker containerization


🏁 Conclusion
This project demonstrates how to combine:
✔ Python OOP
✔ Persistent data storage
✔ Modern Streamlit UI

…to build a real-world mini banking application suitable for learning, college assignments, and small demo systems.

✨ Author / Maintainer
Nistha Diwedi

Feel free to submit issues or request enhancements 👍
