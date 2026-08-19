from flask_sqlalchemy import SQLAlchemy 
db=SQLAlchemy()
class Movie(db.Model):
    __tablename__='movies'
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    genre=db.Column(db.String(100),nullable=False)
    mood_tags=db.Column(db.String(200),nullable=False)
    language=db.Column(db.String(50),nullable=False)
    duration=db.Column(db.Integer,nullable=False)
    rating=db.Column(db.Float,nullable=False)
    description=db.Column(db.Text,nullable=False)
    def to_dict(self):
        return{
            "id":self.id,
            "title":self.title,
            "genre":self.genre,
            "mood_tags":self.mood_tags,
            "language":self.language,
            "duration":self.duration,
            "rating":self.rating,
            "description":self.description
        }