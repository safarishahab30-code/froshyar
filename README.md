markdown
# 🛒 Froshyar (فروشیار) - Multi-vendor Marketplace & Seller Panel

Froshyar is a modular Django-based e-commerce platform featuring a specialized dashboard for sellers, product catalog management, and automated order processing.

---

## 🚀 Features
- **Seller Dashboard:** Real-time metrics on total products, active orders, and pending approvals.
- **Catalog Management:** Product categorization, inventory tracking, and pricing models.
- **Order Lifecycle:** End-to-end status tracking (Pending, Confirmed, Cancelled).
- **RESTful Architecture:** Ready for mobile/front-end integration with Django REST Framework.
- **Clean Configuration:** Modular settings structure separated for Development and Production environments.

---

## 🛠️ Tech Stack
- **Backend:** Python 3.10+, Django 5.1+
- **API:** Django REST Framework (DRF)
- **Database:** SQLite (Development) / PostgreSQL (Production ready)
- **Frontend / UI:** Django Templates, Bootstrap 5 (RTL layout)
- **Data Validation & Tools:** Pydantic, HTTPX, Python-dotenv

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
```bash
   git clone https://github.com/safarishahab30-code/froshyar.git
   cd froshyar
   
Set up the virtual environment:
bash
   python -m venv .venv
   # Windows:
   .\.venv\Scripts\activate
   # Linux/Mac:
   source .venv/bin/activate
   
Install dependencies:
bash
   pip install -r requirements.txt
   
Apply database migrations:
bash
   python manage.py migrate
   
Run the local development server:
bash
   python manage.py runserver
   
Open your browser and navigate to http://127.0.0.1:8000/.

text

#### گام ۲: جایگزینی و ذخیره در VS Code (راحت‌تر و مطمئن‌تر)
پشت همین پنجره نوت‌پد، نرم‌افزار **VS Code** باز است و می‌بینم که فایل `README.md` هم آنجا باز شده:
1. پنجره نوت‌پد را ببند (نیاز به ذخیره‌اش نداری).
2. وارد **VS Code** شو و روی فایل `README.md` کلیک کن.
3. کلیدهای `Ctrl + A` را بزن و متن کپی‌شده بالا را `Ctrl + V` پیست کن.
4. کلیدهای **`Ctrl + S`** را بزن تا ذخیره شود.

#### گام ۳: ارسال به گیت‌هاب
در همان ترمینال پایین VS Code دستورهای زیر را اجرا کن:

```powershell
git add README.md
git commit -m "docs: add structured professional README"
git push origin main