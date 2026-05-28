# Token Bucket Rate Limiter API 🚀

A simple and production-style Token Bucket Rate Limiter built using Python and FastAPI.

This project demonstrates how API rate limiting works using the Token Bucket Algorithm to control the number of requests users can make within a time period.

---

# 📌 Features

* FastAPI REST API
* Token Bucket Rate Limiting
* Per-IP Request Limiting
* Automatic Token Refill
* Middleware-based Protection
* 429 Too Many Requests Handling
* Beginner Friendly
* Lightweight & Easy to Understand

---

# 📂 Project Structure

```bash
token_bucket_project/
│
├── main.py
├── limiter.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Technologies Used

* Python
* FastAPI
* Uvicorn

---

# 📖 What is Token Bucket Algorithm?

The Token Bucket Algorithm is a rate-limiting mechanism used to control API traffic.

* A bucket contains tokens
* Each request consumes one token
* Tokens refill automatically over time
* If no tokens are available, the request is blocked

This helps:

* Prevent API abuse
* Stop spam requests
* Protect backend servers
* Control traffic bursts

---

# 🚀 Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/token_bucket_project.git
```

---

## 2️⃣ Move Into Project Directory

```bash
cd token_bucket_project
```

---

## 3️⃣ Create Virtual Environment (Optional)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

```bash
uvicorn main:app --reload
```

Server will start at:

```bash
http://127.0.0.1:8000
```

---

# 📡 API Endpoints

## Home Endpoint

```http
GET /
```

### Response

```json
{
  "message": "API Working"
}
```

---

## Protected Endpoint

```http
GET /data
```

### Response

```json
{
  "data": "Protected API Data"
}
```

---

# 🚫 Rate Limiting

Current configuration:

```python
CAPACITY = 5
REFILL_RATE = 1
```

Meaning:

* Maximum 5 requests allowed
* 1 token refilled every second

If the limit exceeds:

```json
{
  "message": "Rate limit exceeded"
}
```

Status Code:

```http
429 Too Many Requests
```

---

# 🧠 How It Works

```text
Client Request
      ↓
Middleware Checks Bucket
      ↓
Tokens Available?
   ↙           ↘
 YES            NO
 ↓              ↓
Allow        Block Request
Request      Return 429
```

---

# 🧪 Testing API

## Browser

Open:

```bash
http://127.0.0.1:8000/data
```

Refresh quickly multiple times to hit the limit.

---

## PowerShell

```powershell
1..10 | % { curl http://127.0.0.1:8000/data }
```

---

# 📸 Example Output

## Successful Request

```json
{
  "data": "Protected API Data"
}
```

---

## Blocked Request

```json
{
  "message": "Rate limit exceeded"
}
```

---

# 🔥 Future Improvements

* Redis-based Distributed Rate Limiting
* JWT Authentication
* Per-User Limits
* API Key Authentication
* Docker Support
* Logging & Monitoring
* Async Rate Limiter
* Database Integration

---

# 💡 Real World Use Cases

* Login Protection
* Payment APIs
* AI APIs
* Public APIs
* Chat Applications
* Automation Systems
* SaaS Platforms

---

# 📚 Learning Outcomes

This project helps understand:

* REST APIs
* Middleware
* API Security
* Rate Limiting
* FastAPI
* Backend Architecture
* Production Concepts

---

# 👨‍💻 Author: VIDHI PATEL

Developed using Python & FastAPI for learning backend and API security concepts.

---
