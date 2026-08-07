from models.models import Aluno

class AlunoRepository():
    @staticmethod
    def consulta_tudo():
        return Aluno.query.order_by(Aluno.nome).all()

    @staticmethod
    def consulta_um(aluno_id):
        return Aluno.query.filter(id = aluno_id).first()

    @staticmethod
    def cadastra_um(dados):
        aluno = Aluno()

        aluno.nome = dados["nome"]
        aluno.idade = idade
        aluno.email = email
        aluno.curso = curso
        aluno.ativo = True

        db.session.add(aluno)
        db.session.commit()
        return aluno