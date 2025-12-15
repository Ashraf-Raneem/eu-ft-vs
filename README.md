# ⚽ European Football Standings Dashboard

A full-stack application designed to display accurate European football league standings. This project specifically highlights the top and bottom ranked teams according to the top 5 division across europe in an easy-to-digest, scrollable table format, powered by a PostgreSQL database and a Flask API.

## ✨ Project Features

* **Dual View:** Displays the **top 10** and **bottom 10** teams simultaneously in two separate, independently scrollable tables.
* **Accurate Ordering:** The data is retrieved from the database and ordered based on the custom **`Overall_Position`** column, ensuring the exact rank you require is displayed.
* **Performance:** Uses a lightweight Flask backend and a modern React/TypeScript frontend for optimal responsiveness.
* **Type Safety:** Built with TypeScript to ensure robust data handling and minimize frontend runtime errors.

## 🚀 Technology Stack

This project employs a modern architecture with a clean separation between the frontend and backend.

| Layer | Technology | Key Libraries/Modules | Description |
| :--- | :--- | :--- | :--- |
| **Frontend** | **React & TypeScript** | `react-scripts`, `fetch` | Single Page Application (SPA) responsible for fetching, slicing (top/bottom 10), and presenting the data. |
| **Backend** | **Python & Flask** | `Flask`, `Flask-CORS`, `Flask-SQLAlchemy` | A lightweight RESTful API server that connects to PostgreSQL and serves the raw standing data via the `/api/standings` endpoint. |
| **Database**| **PostgreSQL** | `psycopg2` | Robust, open-source relational database used to store the normalized, pre-sorted league standings. |

## 🛠️ Setup and Installation

Follow these steps to get the project running locally. You will need **Python (3.8+)** and **Node.js (LTS)** installed, as well as access to a running **PostgreSQL instance**. 

### 1. PostgreSQL Database Setup

Before running the backend, ensure your PostgreSQL server is running and accessible.

1.  Create a dedicated database (e.g., `football_db`).
2.  Ensure your data is populated in a table named `standings_table`. Crucially, this table must include the column **`Overall_Position`** which is the integer column used for ordering the teams.

### 2. Backend Setup (Flask API)

Navigate to the directory containing your Flask application (`app.py`).

```bash
# Install dependencies
pip install Flask Flask-CORS Flask-SQLAlchemy psycopg2-binary