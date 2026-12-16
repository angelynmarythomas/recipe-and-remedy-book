import json
import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, session, flash

import sqlite3

load_dotenv()

DB = "recipes.db"
app = Flask(__name__)


app.secret_key = os.getenv("SECRET_KEY") 
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

# Admin access check
def admin_required():
    if not session.get("admin"):
        flash("Access Denied! Admins only.")
        return False
    return True

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin"] = True
            flash("Login successful!")
            return redirect(url_for("home"))
        else:
            flash("Access Denied! Wrong credentials.")
            return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("admin", None)
    flash("Logged out successfully.")
    return redirect(url_for("home"))

# ----------------- DATABASE SETUP -----------------
def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    # Create Recipes table
    c.execute("""
        CREATE TABLE IF NOT EXISTS recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            ingredients TEXT,
            steps TEXT,
            image TEXT,
            comments TEXT,
            rating INTEGER DEFAULT 0
        )
    """)

    # Create Remedies table
    c.execute("""
        CREATE TABLE IF NOT EXISTS remedies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            ingredients TEXT,
            usage TEXT,
            image TEXT,
            comments TEXT,
            rating INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


init_db()   # initialize DB once

# ----------------- ROUTES -----------------

@app.route('/')
def cover():
    return render_template("cover.html")

@app.route('/home')
def home():
    return render_template("index.html")

# ---------- ADD RECIPE ----------
@app.route("/add_recipe")
def add_recipe():
    if not session.get("admin"):
        flash("Access Denied! Admins only.")
        return redirect(url_for("home"))
    return render_template("add_recipe.html")

@app.route("/add_recipe", methods=["POST"])
def save_recipe():
    if not admin_required():
        return redirect(url_for("home"))
    title = request.form["title"]
    ingredients = request.form["ingredients"]
    steps = request.form["steps"]
    image = request.form["image"]

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO recipes (title, ingredients, steps, image) VALUES (?, ?, ?, ?)",
              (title, ingredients, steps, image))
    conn.commit()
    conn.close()

    return redirect(url_for("view_recipes"))

# ---------- ADD REMEDY ----------
@app.route("/add_remedy")
def add_remedy():
    if not session.get("admin"):
        flash("Access Denied! Admins only.")
        return redirect(url_for("home"))
    return render_template("add_remedy.html")

@app.route("/add_remedy", methods=["POST"])
def save_remedy():
    if not admin_required():
        return redirect(url_for("home"))
    name = request.form["title"]
    ingredients = request.form["ingredients"]
    usage = request.form["usage"]
    image = request.form["image"]

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO remedies (name, ingredients, usage, image) VALUES (?, ?, ?, ?)",
              (name, ingredients, usage, image))
    conn.commit()
    conn.close()

    return redirect(url_for("view_remedies"))

# Add comment for remedy
@app.route("/add_remedy_comment/<int:remedy_id>", methods=["POST"])
def add_remedy_comment(remedy_id):
    new_comment = request.form["comment"]
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    current = c.execute("SELECT comments FROM remedies WHERE id=?", (remedy_id,)).fetchone()
    old_comments = current[0] if current[0] else ""
    updated_comments = old_comments + "\n" + new_comment if old_comments else new_comment

    c.execute("UPDATE remedies SET comments=? WHERE id=?", (updated_comments, remedy_id))
    conn.commit()
    conn.close()

    return redirect(url_for("view_remedy", id=remedy_id))

@app.route("/rate_recipe/<int:id>", methods=["POST"])
def rate_recipe(id):
    rating = int(request.form["rating"])  # comes from hidden input

    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("UPDATE recipes SET rating=? WHERE id=?", (rating, id))
    conn.commit()
    conn.close()

    return redirect(url_for("view_recipe", id=id))

@app.route("/rate_remedy/<int:id>", methods=["POST"])
def rate_remedy(id):
    rating = int(request.form["rating"])

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("UPDATE remedies SET rating=? WHERE id=?", (rating, id))
    conn.commit()
    conn.close()

    return redirect(url_for("view_remedy", id=id))




# ---------- VIEW RECIPES ----------
@app.route("/view_recipes")
def view_recipes():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM recipes")
    recipes = c.fetchall()
    conn.close()
    return render_template("view_recipes.html", recipes=recipes)

# ---------- VIEW REMEDIES ----------
@app.route("/view_remedies")
def view_remedies():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM remedies")
    remedies = c.fetchall()
    conn.close()
    return render_template("view_remedies.html", remedies=remedies)

# ---------- VIEW SINGLE RECIPE ----------
@app.route("/view_recipe/<int:id>")
def view_recipe(id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    recipe = c.execute("SELECT * FROM recipes WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("view_recipe.html", recipe=recipe)

# ---------- VIEW SINGLE REMEDY ----------
@app.route("/view_remedy/<int:id>")
def view_remedy(id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    remedy = c.execute("SELECT * FROM remedies WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("view_remedy.html", remedy=remedy)

# ---------- ADD COMMENT ----------
@app.route("/add_comment/<int:recipe_id>", methods=["POST"])
def add_comment(recipe_id):
    new_comment = request.form["comment"]

    conn = sqlite3.connect(DB)
    c = conn.cursor()

    current = c.execute("SELECT comments FROM recipes WHERE id=?", (recipe_id,)).fetchone()
    old_comments = current[0] if current[0] else ""
    updated_comments = old_comments + "\n" + new_comment if old_comments else new_comment

    c.execute("UPDATE recipes SET comments=? WHERE id=?", (updated_comments, recipe_id))
    conn.commit()
    conn.close()

    return redirect(url_for("view_recipe", id=recipe_id))

# ---------- DELETE RECIPE ----------
@app.route("/delete/<int:id>")
def delete_recipe(id):
    if not admin_required():
        return redirect(url_for("home"))
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("DELETE FROM recipes WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("view_recipes"))

# ---------- EDIT RECIPE ----------
@app.route("/edit_recipe/<int:id>")
def edit_recipe(id):
    if not admin_required():
        return redirect(url_for("home"))
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    recipe = c.execute("SELECT * FROM recipes WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("edit_recipe.html", recipe=recipe)

@app.route("/edit_recipe/<int:id>", methods=["POST"])
def update_recipe(id):
    if not admin_required():
        return redirect(url_for("home"))
    title = request.form["title"]
    ingredients = request.form["ingredients"]
    steps = request.form["steps"]
    image = request.form["image"]
    comment = request.form.get("comment", "")

    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        UPDATE recipes
        SET title=?, ingredients=?, steps=?, image=?, comments=?
        WHERE id=?
    """, (title, ingredients, steps, image, comment, id))

    conn.commit()
    conn.close()

    return redirect(url_for("view_recipe", id=id))

# ---------- DELETE REMEDY ----------
@app.route("/delete_remedy/<int:id>")
def delete_remedy(id):
    if not admin_required():
        return redirect(url_for("home"))
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("DELETE FROM remedies WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("view_remedies"))

# ---------- EDIT REMEDY ----------
@app.route("/edit_remedy/<int:id>")
def edit_remedy(id):
    if not admin_required():
        return redirect(url_for("home"))
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    remedy = c.execute("SELECT * FROM remedies WHERE id=?", (id,)).fetchone()
    conn.close()
    return render_template("edit_remedy.html", remedy=remedy)

@app.route("/edit_remedy/<int:id>", methods=["POST"])
def update_remedy(id):
    if not admin_required():
        return redirect(url_for("home"))
    title = request.form["title"]
    ingredients = request.form["ingredients"]
    usage = request.form["usage"]
    image = request.form["image"]
    comment = request.form.get("comment", "")

    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        UPDATE remedies
        SET name=?, ingredients=?, usage=?, image=?, comments=?
        WHERE id=?
    """, (title, ingredients, usage, image, comment, id))

    conn.commit()
    conn.close()

    return redirect(url_for("view_remedy", id=id))

if __name__ == "__main__":
    app.run(debug=False)
