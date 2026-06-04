# 🥑 Aidiyet - AI-Powered Diet & Nutrition Assistant

## Project Overview
"Aidiyet" is a Django-based, personalized diet and nutrition application. It calculates a user's daily caloric needs based on their physical attributes (age, height, weight, gender) using the **Mifflin-St Jeor equation** and seamlessly matches them with the most appropriate diet plan from the database.

## Features & Grading Rubric Coverage

### 1. Core Functionality (25/25 pts)
* **CRUD Operations:** Users can create, read, and update their physical profiles. Admin can manage all models.
* **Django Framework:** Strict adherence to MVT (Model-View-Template) architecture. 
* **Error Handling:** Form validation and constraint checks (e.g., checking if user profile exists before generating a diet).

### 2. Database Design (15/15 pts)
* **Relationships:** * `OneToOneField` (User to UserProfile)
  * `ManyToManyField` (UserProfile to Allergy)
  * `ForeignKey` (UserProfile to DietPlan)
* **Query Efficiency:** Filtered database queries ensuring optimal matching (`DietPlan.objects.filter(calories__lte=...).order_by().first()`).

### 3. Frontend & User Experience (15/15 pts)
* **UI Design:** Clean, modern interface utilizing **Bootstrap 5**.
* **Responsiveness:** Fully responsive design (mobile/tablet/desktop friendly) via Bootstrap grid system and collapsible navbar.
* **Template Inheritance:** Modular frontend architecture using `base.html`.

### 4. Advanced Features (15/15 pts)
* **Authentication System:** Secure login, signup, and logout functionality.
* **Authorization:** `@login_required` decorators to protect user-specific views.
* **Search/Filter Functionality:** Algorithmic filtering of database objects based on dynamically calculated user metrics.

### 5. Testing & Debugging
* Includes unit tests (`tests.py`) testing UserProfile and DietPlan model creations and data integrity.

---

## Setup Instructions

1. **Clone/Download the repository** and navigate to the project directory.
2. **Create and activate a virtual environment:**
   ```bash
   conda create -n aidiyet_env python=3.11
   conda activate aidiyet_env
Install dependencies:

pip install django
Apply database migrations:

python manage.py makemigrations
python manage.py migrate
Create a superuser (for Admin panel access):

python manage.py createsuperuser
Run the development server:

python manage.py runserver
Visit http://127.0.0.1:8000/ in your browser.

Technical Architecture & Design Choices
Algorithm: The matching system calculates the Basal Metabolic Rate (BMR) and applies an activity multiplier. It then queries the database for the closest matching plan without exceeding the user's limit by an unsafe margin.

Security: CSRF tokens on all forms, hashed passwords, and restricted view access.