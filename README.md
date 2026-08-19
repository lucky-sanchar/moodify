# Moodify — Mood-Based Movie Recommendation API

Ek simple Flask + SQLite backend jo user ke mood, genre, language, ya natural language message ke basis pe movies recommend karta hai.

## Tech Stack
- Python
- Flask
- SQLite
- SQLAlchemy (Flask-SQLAlchemy)

## Features
- Movie database jisme 25 sample movies hain (title, genre, mood_tags, language, duration, rating, description)
- Mood/genre/language/duration ke basis pe filtering
- Natural language message se mood detect karna (keyword-based rules)
- Proper error handling (invalid input, no matching results)

## Project Structure

    moodify/
    ├── app.py              # Flask app + API routes
    ├── models.py            # Movie database model
    ├── seed.py               # Sample movies database mein insert karne ka script
    ├── requirements.txt
    └── instance/database.db   # SQLite database (auto-generated)

## Setup Instructions

**1. Repository clone karo:**
```bash
git clone https://github.com/lucky-sanchar/moodify.git
cd moodify
```

**2. Virtual environment banao:**
```bash
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Mac/Linux
```

**3. Dependencies install karo:**
```bash
pip install -r requirements.txt
```

**4. App chalao:**
```bash
python app.py
```

**5. Sample movies add karo:**
```bash
python seed.py
```

Server `http://127.0.0.1:5000` pe chalega.

## API Endpoints

### 1. Get All Movies
```
GET /movies
```

### 2. Get Movie By ID
```
GET /movies/<id>
```
Example: `GET /movies/1`

### 3. Recommend Movies
```
POST /recommend
```
Request Body:
```json
{
  "mood": "happy",
  "genre": "Comedy",
  "language": "Hindi",
  "max_duration": 160
}
```

### 4. Analyze Mood From Message
```
POST /analyze-mood
```
Request Body:
```json
{
  "message": "I am tired and want something funny"
}
```

## Future Improvements
- `/analyze-mood` ko OpenAI API se upgrade karna, taaki natural language ko structured JSON mein convert kiya ja sake.

## Author
Lucky Sanchar
