from flask import Flask, request, jsonify
from models.snacks import Snack, User
from database import db
from flask_login import (
    LoginManager,
    login_user,
    current_user,
    logout_user,
    login_required
)
import bcrypt
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = "your_secret_key"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///snacks.db'

login_manager = LoginManager()
db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'login'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if username and password:
        user = User.query.filter_by(username=username).first()

        if user and bcrypt.checkpw(password.encode(), user.password):
            login_user(user)
            return jsonify({"message": "Login bem-sucedido"})

    return jsonify({"message": "Credenciais inválidas"}), 400


@app.route('/logout', methods=['GET'])
@login_required
def logout():
    logout_user()
    return jsonify({"message": "Logout bem-sucedido!"})


@app.route('/user', methods=['POST'])
def create_user():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if username and password:
        hashed_password = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )

        user = User(
            username=username,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        return jsonify({"message": "Usuário criado com sucesso!"})

    return jsonify({"message": "Dados inválidos!"}), 400

@app.route('/snack', methods=['POST'])
@login_required
def create_snack():
    data = request.json

    nome = data.get('nome')
    desc = data.get('desc')
    date_str = data.get('date')
    is_true = data.get('isTrue')

    if not nome or not date_str:
        return jsonify({"message": "Dados inválidos"}), 400

    # ✅ CONVERSÃO CORRETA DA DATA
    try:
        date = datetime.fromisoformat(date_str)
    except ValueError:
        return jsonify({"message": "Formato de data inválido"}), 400

    # ✅ CONVERSÃO CORRETA DO BOOLEAN
    is_true = str(is_true).lower() == "true"

    snack = Snack(
        nome=nome,
        desc=desc,
        date=date,          # datetime aqui ✔
        isTrue=is_true      # boolean aqui ✔
    )

    db.session.add(snack)
    db.session.commit()

    return jsonify({"message": "Snack criado com sucesso!"}), 201


if __name__ == '__main__':
    app.run(debug=True)
