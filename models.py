from datetime import datetime
from extensions import db,bcrypt

class User(db.Model):
    id = db.Column(db.Integer , primary_key=True)
    username = db.Column(db.String(80),nullable=False)
    email=db.Column(db.String(120),unique=True,nullable=False)
    password_hash=db.Column(db.String(200),nullable=False)
    created_at= db.Column(db.DateTime,default=datetime.utcnow)

    recipes = db.relationship('Recipe',backref='author',lazy=True)

    def set_password(self,password):
        self.password_hash=bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self,password):
        return bcrypt.check_password_hash(self.password_hash,password)
    

class Recipe(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id= db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)

    ingredients = db.relationship('Ingredient',backref='recipe',lazy=True)
    steps=db.relationship('Step',backref='recipe',lazy=True)

class Ingredient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    quantity = db.Column(db.String(50), nullable=True)
    recipe_id=db.Column(db.Integer,db.ForeignKey('recipe.id'),nullable=False)

class Step(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    step_number = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text, nullable=False)
    recipe_id= db.Column(db.Integer,db.ForeignKey('recipe.id'),nullable=False)