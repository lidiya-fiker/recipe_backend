from flask import Flask
from extensions import db,jwt,bcrypt
from models import User,Recipe,Ingredient,Step
from routes.auth import auth_bp
from routes.recipes import recipes_bp



app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:kidiya@localhost:5433/recipe'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'jdtyhriudh trdusihytr duisvyoghrf'
app.config['JWT_SECRET_KEY'] = 'djhoiuhgahoighfiughiu'

db.init_app(app)
jwt.init_app(app)
bcrypt.init_app(app)

app.register_blueprint(auth_bp,url_prefix="/auth")
app.register_blueprint(recipes_bp,url_prefix="/recipes")



if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
