from app import app 
from models import db, Movie
movies_data = [
    {
        "title": "3 Idiots",
        "genre": "Comedy",
        "mood_tags": "happy,funny,relaxed",
        "language": "Hindi",
        "duration": 170,
        "rating": 8.4,
        "description": "Do dost apne engineering college ke dino ko yaad karte hain, jisme comedy aur emotion dono hain."
    },
    {
        "title": "The Shawshank Redemption",
        "genre": "Drama",
        "mood_tags": "inspiring,hopeful,serious",
        "language": "English",
        "duration": 142,
        "rating": 9.3,
        "description": "Ek banker jail mein hope aur friendship ke through survive karta hai."
    },
    {
        "title": "Zindagi Na Milegi Dobara",
        "genre": "Comedy",
        "mood_tags": "happy,relaxed,adventurous",
        "language": "Hindi",
        "duration": 155,
        "rating": 8.2,
        "description": "Teen dost Spain mein road trip pe jaate hain aur life ke baare mein naye lessons seekhte hain."
    },
    {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "mood_tags": "thoughtful,emotional,serious",
        "language": "English",
        "duration": 169,
        "rating": 8.7,
        "description": "Ek astronaut duniya ko bachane ke liye space mein safar karta hai, family ko peeche chhod ke."
    },
    {
        "title": "Andaz Apna Apna",
        "genre": "Comedy",
        "mood_tags": "funny,happy,silly",
        "language": "Hindi",
        "duration": 160,
        "rating": 8.1,
        "description": "Do bewakoof dost ek ameer ladki ko impress karne ki koshish mein confusion create karte hain."
    },
    {
        "title": "The Dark Knight",
        "genre": "Action",
        "mood_tags": "intense,thrilling,serious",
        "language": "English",
        "duration": 152,
        "rating": 9.0,
        "description": "Batman Gotham city ko Joker jaise villain se bachata hai."
    },
    {
        "title": "Dil Chahta Hai",
        "genre": "Drama",
        "mood_tags": "relaxed,emotional,nostalgic",
        "language": "Hindi",
        "duration": 183,
        "rating": 8.1,
        "description": "Teen dosto ki friendship aur life ke different phases ki kahani."
    },
    {
        "title": "Inception",
        "genre": "Sci-Fi",
        "mood_tags": "thoughtful,intense,mind-bending",
        "language": "English",
        "duration": 148,
        "rating": 8.8,
        "description": "Ek thief dreams ke andar dreams mein ideas plant karta hai."
    },
    {
        "title": "Hera Pheri",
        "genre": "Comedy",
        "mood_tags": "funny,happy,silly",
        "language": "Hindi",
        "duration": 156,
        "rating": 8.1,
        "description": "Teen bewakoof dost galti se ek kidnapping scheme mein phas jaate hain."
    },
    {
        "title": "Forrest Gump",
        "genre": "Drama",
        "mood_tags": "emotional,inspiring,heartwarming",
        "language": "English",
        "duration": 142,
        "rating": 8.8,
        "description": "Ek simple aadmi ki life journey jo historical events se judi hoti hai."
    },
    {
        "title": "Queen",
        "genre": "Drama",
        "mood_tags": "inspiring,happy,empowering",
        "language": "Hindi",
        "duration": 146,
        "rating": 8.2,
        "description": "Ek ladki apni cancelled shaadi ke baad solo honeymoon pe jaati hai aur khud ko discover karti hai."
    },
    {
        "title": "The Avengers",
        "genre": "Action",
        "mood_tags": "thrilling,exciting,fun",
        "language": "English",
        "duration": 143,
        "rating": 8.0,
        "description": "Superheroes ek team banate hain duniya ko bachane ke liye."
    },
    {
        "title": "Chak De India",
        "genre": "Drama",
        "mood_tags": "inspiring,motivating,emotional",
        "language": "Hindi",
        "duration": 153,
        "rating": 8.2,
        "description": "Ek ex-hockey player women's team ko coach karke unhe world champion banata hai."
    },
    {
        "title": "Titanic",
        "genre": "Romance",
        "mood_tags": "emotional,romantic,sad",
        "language": "English",
        "duration": 195,
        "rating": 7.9,
        "description": "Do log Titanic ship pe pyaar mein padte hain, ek tragic ending ke saath."
    },
    {
        "title": "Munna Bhai MBBS",
        "genre": "Comedy",
        "mood_tags": "funny,happy,heartwarming",
        "language": "Hindi",
        "duration": 156,
        "rating": 8.1,
        "description": "Ek gangster doctor banne ki koshish karta hai aur medical system ko naye tareeke se dekhta hai."
    },
    {
        "title": "The Pursuit of Happyness",
        "genre": "Drama",
        "mood_tags": "inspiring,emotional,motivating",
        "language": "English",
        "duration": 117,
        "rating": 8.0,
        "description": "Ek father apne bete ke saath struggle karke ek successful career banata hai."
    },
    {
        "title": "Golmaal",
        "genre": "Comedy",
        "mood_tags": "funny,silly,happy",
        "language": "Hindi",
        "duration": 155,
        "rating": 6.8,
        "description": "Confusion aur comedy se bhari ek entertaining family film."
    },
    {
        "title": "Parasite",
        "genre": "Thriller",
        "mood_tags": "intense,thoughtful,dark",
        "language": "Korean",
        "duration": 132,
        "rating": 8.5,
        "description": "Ek poor family ek rich family ki zindagi mein dhire dhire ghuस jaati hai, jiske dark consequences hote hain."
    },
    {
        "title": "Taare Zameen Par",
        "genre": "Drama",
        "mood_tags": "emotional,heartwarming,inspiring",
        "language": "Hindi",
        "duration": 165,
        "rating": 8.3,
        "description": "Ek dyslexic bachche ki story jise ek caring teacher uska talent pehchanne mein madad karta hai."
    },
    {
        "title": "La La Land",
        "genre": "Romance",
        "mood_tags": "emotional,dreamy,romantic",
        "language": "English",
        "duration": 128,
        "rating": 8.0,
        "description": "Do dreamers Los Angeles mein pyaar aur ambition ke beech balance dhoondte hain."
    },
    {
        "title": "Lagaan",
        "genre": "Drama",
        "mood_tags": "inspiring,intense,emotional",
        "language": "Hindi",
        "duration": 224,
        "rating": 8.1,
        "description": "Ek village apne aap ko heavy tax se bachane ke liye British officers ko cricket mein challenge karta hai."
    },
    {
        "title": "Get Out",
        "genre": "Thriller",
        "mood_tags": "intense,scary,thought-provoking",
        "language": "English",
        "duration": 104,
        "rating": 7.7,
        "description": "Ek aadmi apni girlfriend ke family se milne jaata hai aur disturbing secrets discover karta hai."
    },
    {
        "title": "Barfi!",
        "genre": "Romance",
        "mood_tags": "happy,emotional,quirky",
        "language": "Hindi",
        "duration": 151,
        "rating": 8.1,
        "description": "Ek deaf-mute ladka do ladkiyo ke saath apni unique love story jeeta hai."
    },
    {
        "title": "Toy Story",
        "genre": "Animation",
        "mood_tags": "happy,funny,heartwarming",
        "language": "English",
        "duration": 81,
        "rating": 8.3,
        "description": "Toys ki ek zindagi jab unka owner naye toys leke aata hai."
    },
    {
        "title": "Pink",
        "genre": "Drama",
        "mood_tags": "intense,thoughtful,empowering",
        "language": "Hindi",
        "duration": 136,
        "rating": 8.1,
        "description": "Teen ladkiyan apni consent aur respect ke liye court mein fight karti hain."
    }
]
def seed_database():
    with app.app_context():
        existing_count = Movie.query.count()
        if existing_count>0:
            print(f"Database mein already {existing_count} movies hain. Seeding skip kar rahe hain.")
            print("Agar dobara seed karna hai, pehle database.db file delete karo.")
            return
        for movie_dict in movies_data:
            new_movie = Movie(**movie_dict)
            db.session.add(new_movie)
        db.session.commit()
        print(f"Successfully {len(movies_data)} movies database mein add ho gayi!")
if __name__ == '__main__':
    seed_database()