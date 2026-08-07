from models.models import Aluno
from database import db

class AlunoRepository():
    @staticmethod
    def consulta_tudo():
        return Aluno.query.order_by(Aluno.nome).all()

    @staticmethod
    def consulta_um(aluno_id):
        return Aluno.query.filter(id = aluno_id).first()

    @staticmethod
    def cadastrar_aluno(dados):
        aluno = Aluno(
            nome=dados['nome'],
            idade=dados['idade'],
            email=dados['email'],
            curso=dados['curso'],
            ativo=dados['ativo']
        )
        db.session.add(aluno)
        db.session.commit()
        return aluno

    @staticmethod
    def pesquisa_email(email):
        email = Aluno.query.filter_by(email=email).first()
        return email