import os
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

from utils.detector import detect_food_items
from utils.inventory_manager import InventoryManager
from utils.expiry import get_default_expiry_date, expiry_warning, remaining_days
from utils.recipe import recommend_recipes

app = Flask(__name__)
app.config["SECRET_KEY"] = "smart-fridge-secret"
app.config["UPLOAD_FOLDER"] = os.path.join(os.path.dirname(__file__), "static", "uploads")
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

inventory_manager = InventoryManager()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        if "image" not in request.files:
            flash("No image selected.")
            return redirect(url_for("upload"))

        file = request.files["image"]
        if file.filename == "":
            flash("No image selected.")
            return redirect(url_for("upload"))

        filename = secure_filename(file.filename)
        image_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(image_path)

        detections = detect_food_items(image_path)

        for item in detections:
            expiry_date = get_default_expiry_date(item["label"])
            inventory_manager.add_item(item["label"], item["confidence"], expiry_date)

        return render_template(
            "result.html",
            image_path=image_path,
            detections=detections,
            uploaded_filename=filename,
        )

    return render_template("upload.html")


@app.route("/inventory")
def inventory():
    items = inventory_manager.list_items()
    for item in items:
        item["remaining_days"] = remaining_days(item.get("expiry_date"))
        item["warning"] = expiry_warning(item)
    return render_template("inventory.html", items=items)


@app.route("/inventory/delete/<int:item_id>", methods=["POST"])
def delete_item(item_id):
    inventory_manager.delete_item(item_id)
    flash("Item removed from inventory.")
    return redirect(url_for("inventory"))


@app.route("/recipes")
def recipes():
    items = inventory_manager.list_items()
    ingredient_names = [item["name"] for item in items]
    recipe_list = recommend_recipes(ingredient_names)
    return render_template("recipes.html", recipes=recipe_list)


if __name__ == "__main__":
    app.run(debug=True)
