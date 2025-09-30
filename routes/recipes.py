from flask import Blueprint,request,jsonify
from flask_jwt_extended import jwt_required,get_jwt_identity
from models import Recipe, Ingredient,Step,db


recipes_bp=Blueprint('recipes',__name__)

@recipes_bp.route('/',methods=['POST'])
@jwt_required()
def create_recipe():
    user_id = get_jwt_identity()
    data = request.get_json()

    recipe = Recipe(
        title = data.get("title"),
        description=data.get("description"),
        user_id=user_id)
    db.session.add(recipe)
    db.session.commit()

    return jsonify({"message":"Recipe created","id":recipe.id}),201

@recipes_bp.route("/recipes",methods=["GET"])
def get_recipes():
    recipes = Recipe.query.all()
    result=[]
    for r in recipes:
        result.append({
            "id":r.id,
            "title":r.title,
            "description": r.description,
            "author": r.author.username,
            "created_at": r.created_at
            
        })
        return jsonify(result),200

@recipes_bp.route("/recipes/<int:recipe_id>",methods=["GET"])
def get_recipe(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    return jsonify({
        "id":recipe.id,
        "title":recipe.title,
        "description":recipe.description,
        "author": recipe.author.username,
        "ingredients": [{"id": i.id, "name": i.name, "quantity": i.quantity} for i in recipe.ingredients],
        "steps": [{"id": s.id, "step_number": s.step_number, "description": s.description} for s in recipe.steps]
    }),200

@recipes_bp.route("/recipes/<int:recipe_id>", methods=["PUT"])
@jwt_required()
def update_recipe(recipe_id):
    user_id = get_jwt_identity()
    recipe = Recipe.query.get_or_404(recipe_id)

    if recipe.user_id != user_id:
        return jsonify({"message": "Not authorized"}), 403
    
    data = request.get_json()
    recipe.title = data.get("title", recipe.title)
    recipe.description = data.get("description", recipe.description)

    db.session.commit()
    return jsonify({"message": "Recipe updated"}), 200


@recipes_bp.route("/recipes/<int:recipe_id>", methods=["DELETE"])
@jwt_required()
def delete_recipe(recipe_id):
    user_id = get_jwt_identity()
    recipe = Recipe.query.get_or_404(recipe_id)

    if recipe.user_id != user_id:
        return jsonify({"message": "Not authorized"}), 403

    db.session.delete(recipe)
    db.session.commit()
    return jsonify({"message": "Recipe deleted"}), 200


@recipes_bp.route("/recipes/<int:recipe_id>/ingredients", methods=["POST"])
@jwt_required()
def add_ingredient(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    data = request.get_json()

    ingredient = Ingredient(
        name=data.get("name"),
        quantity=data.get("quantity"),
        recipe_id=recipe.id
    )
    db.session.add(ingredient)
    db.session.commit()

    return jsonify({"message": "Ingredient added"}), 201



@recipes_bp.route("/recipes/<int:recipe_id>/steps", methods=["POST"])
@jwt_required()
def add_step(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    data = request.get_json()

    step = Step(
        step_number=data.get("step_number"),
        description=data.get("description"),
        recipe_id=recipe.id
    )
    db.session.add(step)
    db.session.commit()

    return jsonify({"message": "Step added"}), 201



