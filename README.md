# Recipe and Remedy Book

A web-based application developed using Python and Flask that allows users to explore recipes and home remedies. The application provides separate admin and viewer access.

**Developed by:** YOUR_NAME_1 and YOUR_NAME_2

## How the Application Works

1. **Cover page:** The app opens on a cover page showing the project title and the authors' names, with an **Explore** button.
2. **Home page:** Clicking **Explore** opens the home page, which has options to **View Recipes**, **Add Recipe**, **View Remedies** and **Add Remedy**. It also has links to medical products for reference.
3. **View Recipes:** Recipes appear as cards, each showing a picture and the recipe name.
4. **Recipe details:** Clicking a recipe card opens a page with the recipe name, picture, ingredients and ratings.
5. **View Remedies:** Remedies appear as cards in the same way, with a picture and name.
6. **Remedy details:** Clicking a remedy card opens a page with the remedy name, picture, ingredients, usage instructions and ratings.

## User Roles

### Admin
- Admin login and logout.
- Add new recipes and home remedies.
- Edit existing recipes and remedies.
- Delete recipes and remedies.

### Viewer
- Browse recipes and remedies as picture cards.
- View details, ingredients and usage instructions.
- View and submit ratings and comments.
- Find links to medical products on the home page (for reference only).
- Viewers **cannot** add, edit or delete recipes or remedies. These actions are available to the admin only.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- python-dotenv

## Project Structure

```text
RecipeBook/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── static/
│   └── style.css
└── templates/
    ├── add_recipe.html
    ├── add_remedy.html
    ├── cover.html
    ├── edit_recipe.html
    ├── edit_remedy.html
    ├── index.html
    ├── login.html
    ├── recipe_details.html
    ├── remedy_details.html
    ├── view_recipe.html
    ├── view_recipes.html
    ├── view_remedies.html
    └── view_remedy.html
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd RecipeBook
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the same folder as `app.py`, using `.env.example` as a reference. Set your own values for:

- `SECRET_KEY`
- `ADMIN_USERNAME`
- `ADMIN_PASSWORD`

The admin login credentials come from these variables. Do not share or upload your actual `.env` file.

### 5. Run the application

```bash
python app.py
```

Open your browser and visit: http://127.0.0.1:5000/

## Database

The application uses SQLite to store recipe and remedy information. The database and required tables are created automatically when the application starts. The local database file is not included in the repository.

## Disclaimer

Home remedies are for general information only and are not a substitute for professional medical advice. Product links are for reference only and are not endorsements.

## Authors

Designed and developed by Angelyn  using Python, Flask, SQLite, HTML and CSS.

Project team: Angelyn and Shreya.