from flask import Flask , jsonify, request
from models import db, Movie
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
@app.route('/')
def home():
    return {"message": "Moodify API is running!"}
@app.route('/movies',methods=['GET'])
def get_all_movies():
    all_movies= Movie.query.all()
    movies_list=[movie.to_dict() for movie in all_movies]
    return jsonify({
        "count": len(movies_list),
        "movies":movies_list
    }),200
@app.route('/movies/<int:movie_id>', methods=['GET'])
def get_movie_by_id(movie_id):
    movie = Movie.query.get(movie_id)
    if movie is None:
        return jsonify({
            "error": f"Movie with id {movie_id} not found"
        }), 404 
    return jsonify(movie.to_dict()), 200
@app.route('/recommend', methods=['POST'])
def recommend_movies():
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({
            "error": "Request body mein valid JSON bhejo. Content-Type: application/json hona chahiye."
        }), 400  
    mood = data.get('mood')
    genre = data.get('genre')
    language = data.get('language')
    max_duration = data.get('max_duration')
    query = Movie.query
    if mood:
        query = query.filter(Movie.mood_tags.ilike(f'%{mood}%'))
    if genre:
        query = query.filter(Movie.genre.ilike(genre))
    if language:
        query = query.filter(Movie.language.ilike(language))
    if max_duration:
        if not isinstance(max_duration, (int, float)):
            return jsonify({
                "error": "max_duration ek number hona chahiye (minutes mein)"
            }), 400
        query = query.filter(Movie.duration <= max_duration)
    results = query.all()
    if len(results) == 0:
        return jsonify({
            "message": "Koi movie nahi mili in filters ke saath. Try different mood/genre/language.",
            "movies": []
        }), 200
    movies_list = [movie.to_dict() for movie in results]

    return jsonify({
        "count": len(movies_list),
        "movies": movies_list
    }), 200
MOOD_KEYWORDS = {
    "tired": {"mood": "relaxed", "genres": ["Comedy", "Drama"]},
    "stressed": {"mood": "relaxed", "genres": ["Comedy", "Drama"]},
    "sad": {"mood": "emotional", "genres": ["Drama", "Romance"]},
    "happy": {"mood": "happy", "genres": ["Comedy"]},
    "funny": {"mood": "funny", "genres": ["Comedy"]},
    "bored": {"mood": "exciting", "genres": ["Action", "Thriller"]},
    "excited": {"mood": "thrilling", "genres": ["Action", "Sci-Fi"]},
    "romantic": {"mood": "romantic", "genres": ["Romance"]},
    "scared": {"mood": "intense", "genres": ["Thriller"]},
    "inspired": {"mood": "inspiring", "genres": ["Drama"]},
    "thoughtful": {"mood": "thoughtful", "genres": ["Sci-Fi", "Drama"]},
}
@app.route('/analyze-mood', methods=['POST'])
def analyze_mood():
    """
    User ka natural language message leta hai (jaise "I am tired and want
    something funny") aur keyword matching se mood/genre nikaalta hai.
    """
    data = request.get_json(silent=True)

    if data is None or 'message' not in data:
        return jsonify({
            "error": "Request body mein 'message' field bhejo, JSON format mein."
        }), 400
    message = data.get('message', '')
    if not isinstance(message, str) or message.strip() == '':
        return jsonify({
            "error": "'message' ek non-empty string honi chahiye."
        }), 400
    message_lower = message.lower()
    detected_mood = None
    detected_genres = []
    for keyword, info in MOOD_KEYWORDS.items():
        if keyword in message_lower:
            detected_mood = info["mood"]
            detected_genres.extend(info["genres"])
    if detected_mood is None:
        detected_mood = "happy"
        detected_genres = ["Comedy"]
    detected_genres = list(set(detected_genres))
    query = Movie.query.filter(Movie.mood_tags.ilike(f'%{detected_mood}%'))
    results = query.all()
    movies_list = [movie.to_dict() for movie in results]
    return jsonify({
        "detected_mood": detected_mood,
        "detected_genres": detected_genres,
        "count": len(movies_list),
        "movies": movies_list
    }), 200
with app.app_context():
    db.create_all()
if __name__ == '__main__':
    app.run(debug=True)