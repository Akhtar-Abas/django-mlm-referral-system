# Django Multi-Level Referral System (5-Levels) 🚀

A robust REST API built with **Django** and **Django REST Framework** that implements a 5-level multi-level marketing (MLM) referral logic. This system automatically tracks and updates a user's network tree up to five levels deep upon signup.

## 🌟 Key Features

- **Automated 5-Level Networking:** When a new user signs up using a referral code, their ID is automatically pushed into the `level1` to `level5` lists of their respective seniors.
- **Dynamic Attribute Mapping:** Uses Python's `getattr` and `setattr` for clean, dynamic field updates.
- **Unique Referral Codes:** Generates 8-character unique UUID-based referral codes for every new user.
- **Network Data APIs:** - Fetch total counts for all levels.
    - Retrieve specific member lists for any level (1-5).
    - Auto-detect the highest active level in a user's network.

## 🛠️ Tech Stack

- **Backend:** Python 3.x, Django 4.x
- **API Framework:** Django REST Framework (DRF)
- **Database:** SQLite (Default) / PostgreSQL
- **Utilities:** UUID for unique identifiers

## 📂 Project Structure (Core Logic)

The core logic resides in the `signup_user` view, which handles:
1. User creation and password hashing.
2. Profile generation with a unique referral code.
3. A `while` loop that traverses up the "Referrer Chain" to update seniors' network lists.

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/Akhtar-Abas/django-mlm-referral-system.git](https://github.com/Akhtar-Abas/django-mlm-referral-system.git)
cd django-mlm-referral-system