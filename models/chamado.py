from database import db
from datetime import datetime

class Chamado(db.Model):
    __tablename__ = 'chamados'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.String(150), unique=True, nullable=False)
    prioridade = db.Column(db.String(5), nullable=False)
    status = db.Column(db.Boolean, default=True)
    tecnico = db.Column(db.String(120), nullable=False)
    data_abertura = db.Column(db.DateTime, default=datetime.now)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
