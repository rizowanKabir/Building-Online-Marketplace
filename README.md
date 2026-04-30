# 🛒 Online Marketplace (Django Project)

A full-featured online marketplace built with Django where users can buy, sell, and communicate with each other.

## 🚀 Features

- 👤 User Authentication (Signup / Login / Logout)
- 🛍️ Item Listings (Create, View, Browse)
- 📂 Categories for Items
- 🔍 Search Functionality
- 💬 Conversation System (Buyer ↔ Seller chat)
- 📊 User Dashboard (Manage your items)
- 🖼️ Image Upload for Items

---

## 🏗️ Project Structure

puddle/
│── core/ # Main pages (home, contact, etc.)
│── item/ # Item model, views, forms
│── dashboard/ # User dashboard
│── conversation/ # Messaging system
│── templates/ # HTML templates
│── media/ # Uploaded images
│── puddle/ # Project settings
│── manage.py


---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/online-marketplace.git
cd online-marketplace

2. Create virtual environment
python -m venv env
source env/bin/activate   # Linux / Mac
env\Scripts\activate      # Wi
ndows


### 3. Install dependencies

pip install django,pillow


4. Run migrations
python manage.py makemigrations
python manage.py migrate

5. Create superuser

python manage.py createsuperuser

6. Run the server
python manage.py runserver
Visit 👉 http://127.0.0.1:8000/

📸 Screens / Pages
Home Page
Item Detail Page
Category Items Page
Dashboard
Inbox (Messaging System)
Login / Signup


🔑 Apps Overview
🧩 Core App
Handles homepage, base layout, and general views
🛒 Item App
Item model
Category system
Create / Edit / Delete items
💬 Conversation App
Messaging between users
Inbox system
📊 Dashboard App
Manage user items
Personal dashboard
🧠 Learning Purpose

This project is great for learning:

Django MVT architecture
Authentication system
CRUD operations
File upload (images)
Relationships (ForeignKey)
Messaging system implementation
⚠️ Notes

🔮 Future Improvements
✅ REST API (Django REST Framework)
💳 Payment Integration (SSLCommerz / Stripe)
⭐ Reviews & Ratings
🔔 Notifications
📱 Mobile responsive UI improvement
🔍 Advanced filtering

Rizowan Kabir
CSE Graduate | Aspiring AI Engineer 🚀
