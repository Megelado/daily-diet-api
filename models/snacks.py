from database import db
from flask_login import UserMixin

class Snack(db.Model, UserMixin):
  
  id = db.Column(db.Integer, primary_key=True)
  nome = db.Column(db.String(255), nullable=False)
  desc = db.Column(db.String(255), nullable=False)
  date = db.Column(db.DateTime, nullable=False)
  isTrue = db.Column(db.Boolean, default=False)

  def to_dict(self):
    return {
      "id": self.id,
      "nome": self.nome,
      "desc": self.desc,
      "date": self.date.isoformat() if self.date else None,
      "isTrue": self.isTrue
    }

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)