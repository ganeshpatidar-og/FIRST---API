# First-Api 🚀

A RESTful API built with **Flask**, **Flask-Smorest**, **JWT Authentication**, and **MySQL**.  
This project provides user authentication and CRUD operations on items.



## ⚙️ Features
- 🔑 User **registration, login, logout** with JWT authentication  
- 🛡️ Protected endpoints using **Bearer Token (JWT)**  
- 📦 CRUD operations on **items**  
- 🗄️ MySQL database integration  
- 🧾 API documentation auto-generated with **Flask-Smorest**  

<img width="1920" height="1080" alt="Screenshot (119)" src="https://github.com/user-attachments/assets/41640516-0520-41bf-95c7-ca602b79b231" />


## 📂 Project Structure
First-Api/
│── db/ # Database layer
│ ├── user.py
│ └── item.py
│
│── resources/ # API endpoints
│ ├── users.py
│ └── items.py
│
│── schemas/ # Marshmallow schemas
│
│── blocklist.py # Token blocklist (logout handling)
│── app.py # Main Flask app entry point
│── requirements.txt # Python dependencies
│── .gitignore
│── README.md



## 🛠️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/First-Api.git
cd First-Api
2. Create a virtual environment
python -m venv .venv
Activate it:
Windows (PowerShell): .venv\Scripts\Activate.ps1

3. Install dependencies

pip install -r requirements.txt
⚡ Environment Variables
Create a .env file in the project root with:

FLASK_APP=app.py
FLASK_ENV=development
JWT_SECRET_KEY=your-secret-key
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=firstapi

▶️ Run the Project
flask run
The app will be available at:
👉 http://127.0.0.1:5000

🔑 Authentication
This project uses JWT Bearer Tokens.

Login → POST /login → returns access_token

Use Authorization: Bearer <access_token> in headers to access protected routes

Logout → POST /logout → invalidates the token

📬 API Endpoints
👤 Users
POST /login → User login

POST /logout → User logout

POST /user → Register new user (can be protected if admin logic added)

GET /user?id=<id> → Get user by ID

DELETE /user?id=<id> → Delete user

📦 Items
GET /items → Get all items (JWT required)

POST /items → Add new item (JWT required)

PUT /items?id=<id> → Update item (JWT required)

DELETE /items?id=<id> → Delete item (JWT required)

📝 License
This project is open-source and available under the MIT License.

