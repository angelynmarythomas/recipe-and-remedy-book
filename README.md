
# Recipe and Remedy Book

A web-based application built using Python and Flask that allows users to explore recipes and home remedies. It provides separate admin and viewer access to manage and browse information.

## Features

### Admin
- Secure admin login and logout.
- Add new recipes and remedies.
- Edit existing recipes and remedies.
- Delete recipes and remedies.

### Viewer
- Login and logout.
- Browse available recipes.
- Browse available remedies.
- View recipe and remedy details.
- Add comments and ratings (if enabled).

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
│
├── app.py
├── requirements.txt
├── .gitignore
├── static/
│   └── style.css
│
├── templates/
│   ├── add_recipe.html
│   ├── add_remedy.html
│   ├── cover.html
│   ├── edit_recipe.html
│   ├── edit_remedy.html
│   ├── index.html
│   ├── login.html
│   ├── recipe_details.html
│   ├── remedy_details.html
│   ├── view_recipe.html
│   ├── view_recipes.html
│   ├── view_remedies.html
│   └── view_remedy.html
│
└── recipes.db (local database; not included in GitHub)
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd RecipeBook
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the same folder as `app.py`.

Add the following variables with your own values:

```env
SECRET_KEY=your_secret_key
ADMIN_USERNAME=your_admin_username
ADMIN_PASSWORD=your_strong_admin_password
```

Do not upload your `.env` file to GitHub.

### 5. Run the application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000/

## Database

The application uses SQLite to store recipe and remedy information. The database file is maintained locally and is not included in the public repository.

## Author

Developed as an individual project using Python, Flask, SQLite, HTML and CSS.
