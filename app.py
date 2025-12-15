# app.py (using Flask-SQLAlchemy for PostgreSQL)
from flask import Flask, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

load_dotenv()
app = Flask(__name__)
CORS(app)

# --- PostgreSQL Configuration ---
# Format: postgresql://user:password@host:port/database_name
app.config['SQLALCHEMY_DATABASE_URI'] = \
    os.getenv("DATABASE")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- Define the Database Model (ORM) ---
# This mirrors the structure of your standings_table


class Standing(db.Model):
    __tablename__ = os.getenv('DATABASE_TABLE')

    # Map the database columns to Python class attributes
    # The primary key must be defined.
    position = db.Column('Position', db.Integer,  primary_key=True)
    league_position = db.Column(
        'League Position', db.Integer)
    team_name = db.Column('Team Name', db.String(100), nullable=False)
    games_played = db.Column('Games Played', db.Integer)
    points = db.Column('Points', db.Integer)
    goal_difference = db.Column('Goal Difference', db.Integer)
    team_crest = db.Column('Team Crest', db.String(255))
    # Note: 'Team ID' column is omitted here for simplicity but can be added back

# --- API Endpoint ---


@app.route('/api/standings', methods=['GET'])
def get_standings():
    """
    Fetches all league standings from the PostgreSQL database using SQLAlchemy.
    """
    try:
        # Use SQLAlchemy to query the database, ensuring it is ordered by position
        standings_query = Standing.query.all()

        # Convert the list of Standing objects to a list of dictionaries (JSON serializable)
        standings_data = []
        for team in standings_query:
            standings_data.append({
                'position': team.position,
                'leaguePosition': team.league_position,
                'teamName': team.team_name,
                'gamesPlayed': team.games_played,
                'points': team.points,
                'goalDifference': team.goal_difference,
                'teamCrest': team.team_crest
            })

        return jsonify(standings_data)

    except Exception as e:
        print(f"PostgreSQL connection error or query failed: {e}")
        return jsonify({"error": "Could not retrieve standings data."}), 500


if __name__ == '__main__':
    # You would typically not run the database creation here in a production setup,
    # but for testing, you can create the tables based on the models defined above:
    with app.app_context():
        # This will create the 'standings_table' if it doesn't exist.
        # Ensure your external script has already populated this table with data.
        db.create_all()

    app.run(debug=True)
