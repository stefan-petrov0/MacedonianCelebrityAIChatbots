import re
import os
import io
import sys
import fitz 
from openai import OpenAI
from dotenv import load_dotenv
from models import db, Bot, User
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify


UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt', 'pdf'}
load_dotenv()


# -------- App Setup --------

app = Flask(__name__)
app.secret_key = "your-secret-key"

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URI")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')  # or 'static/uploads'

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

db.init_app(app)
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)



# -------- OpenAI API --------

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(
    api_key=OPENAI_API_KEY
)



# -------- FUNCTIONS --------

def extract_text_from_pdf(file_path):
    try:
        text = ""
        with fitz.open(file_path) as doc:
            for page in doc:
                text += page.get_text()
        return text.strip()
    except Exception as e:
        print(f"[ERROR] Failed to read PDF: {e}")
        return ""

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS



# -------- ROUTES --------

@app.route("/")
def index():
    return redirect(url_for("home"))


@app.route("/home")
def home():
    bots = Bot.query.order_by(Bot.created_at.asc()).all()
    return render_template("home.html", bots=bots)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            session["user"] = user.username
            session["is_admin"] = user.is_admin

            flash("Успешна најава!", "success")
            return redirect(url_for("home"))
        else:
            flash("Невалидни креденцијали", "error")
            return render_template("login.html", error="Невалиден логин")
        
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        confirmPassword = request.form["confirmPassword"]

        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash("Корисничкото име веќе постои.", "error")
            return render_template("register.html")

        if password != confirmPassword:
            flash("Лозинките не се совпаѓаат.", "error")
            return render_template("register.html")
        
        if len(password) < 8 or not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
            flash("Лозинката мора да има најмалку 8 карактери, барем едно буквa и едно бројка.", "error")
            return render_template("register.html")

        # Create new user
        hashed_password = generate_password_hash(password)
        new_user = User(username=username, password=hashed_password, is_admin=False)

        db.session.add(new_user)
        db.session.commit()

        # Log the user in
        session["user"] = new_user.username
        session["is_admin"] = new_user.is_admin

        flash("Успешна регистрација!", "success")
        return redirect(url_for("home"))

    return render_template("register.html")


@app.route("/chat/<username>", methods=["GET", "POST"])
def chat(username):
    if "user" not in session:
        return redirect(url_for("login"))
    
    bot = Bot.query.filter_by(username=username).first_or_404()
    return render_template("chat.html", bot=bot)


@app.route('/add-bot', methods=['GET', 'POST'])
def add_bot():
    if request.method == 'POST':
        try:
            # Extract form data
            first_name = request.form.get('first_name')
            last_name = request.form.get('last_name')
            username = request.form.get('username')
            image_url = request.form.get('image_url')
            famous_for = request.form.get('famous_for')
            prompt = request.form.get('prompt')

            # Handle file uploads
            uploaded_files = request.files.getlist('documents')
            saved_files = []

            for file in uploaded_files:
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    file_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{username}_{filename}")
                    file.save(file_path)
                    saved_files.append(file_path)

            new_bot = Bot(
                first_name=first_name,
                last_name=last_name,
                username=username,
                image_url=image_url,
                famous_for=famous_for,
                prompt=prompt,
                files=";".join(saved_files)
            )

            db.session.add(new_bot)
            db.session.commit()

            flash('Успешно додадовте нов бот!', 'success')
            return redirect(url_for('home'))

        except Exception as e:
            db.session.rollback()
            print(f"[ERROR] Failed to add bot: {e}")
            flash('Се случи грешка при додавање на ботот.', 'error')
            return redirect(url_for('add_bot'))

    return render_template("AddChat.html")


@app.route('/delete-bot/<int:bot_id>', methods=['POST'])
def delete_bot(bot_id):
    bot = Bot.query.get_or_404(bot_id)

    if bot.files:
        for file_path in bot.files.split(";"):
            if os.path.exists(file_path):
                os.remove(file_path)

    db.session.delete(bot)
    db.session.commit()
    flash(f'Ботот {bot.first_name} {bot.last_name} е избришан.', 'success')
    return redirect(url_for('home'))


@app.route('/edit-bot/<int:bot_id>', methods=['GET', 'POST'])
def edit_bot(bot_id):
    bot = Bot.query.get_or_404(bot_id)

    if request.method == 'POST':
        bot.first_name = request.form.get('first_name')
        bot.last_name = request.form.get('last_name')
        bot.username = request.form.get('username')
        bot.image_url = request.form.get('image_url')
        bot.famous_for = request.form.get('famous_for')
        bot.prompt = request.form.get('prompt')

        # Handle new uploaded files
        uploaded_files = request.files.getlist('documents')
        new_files = []

        for file in uploaded_files:
            if file and allowed_file(file.filename):

                filename = file.filename
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{bot.username}_{filename}")
                file.save(file_path)
                new_files.append(file_path)

        print(new_files)
        print(uploaded_files)

        # If new files are uploaded, update. Otherwise, keep old ones.
        if new_files:
            files=";".join(new_files)
            bot.files = files

        try:
            db.session.commit()
            flash('Ботот е успешно ажуриран!', 'success')
            return redirect(url_for('home'))
        except Exception as e:
            db.session.rollback()
            print(f"[ERROR] Failed to update bot: {e}")
            flash('Се случи грешка при ажурирањето.', 'error')

    return render_template('EditBot.html', bot=bot)


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


@app.route('/communicate/<int:bot_id>', methods=['POST'])
def chatBot(bot_id):
    data = request.get_json()
    user_message = data.get('message')

    if not user_message:
        return jsonify({"error": "Missing message"}), 400

    bot = Bot.query.get_or_404(bot_id)
    pdf_context = ""
    if bot.files:
        pdf_context = extract_text_from_pdf(bot.files)

    messages = [
        {"role": "system", "content": bot.prompt+pdf_context+" Одговорите нека бидат кратки и немора да има референца во секоја порака, сепак зборувај природно. КОРИСТИ МАКЕДОНСКИ ЈАЗИК."},
        {"role": "user", "content": user_message}
    ]

    try:
        response = client.chat.completions.create(
            model="gpt-5-mini",
            store=True,
            messages=messages
        )

        bot_reply = response.choices[0].message.content.strip()
        print(bot_reply)
        return jsonify({"reply": bot_reply})

    except Exception as e:
        print(f"[ERROR] OpenAI API failed: {e}")
        return jsonify({"error": "Failed to get reply from bot."}), 500



if __name__ == "__main__":
    app.run(debug=True)