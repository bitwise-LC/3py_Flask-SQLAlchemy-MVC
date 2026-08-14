from models.usuario import Usuario
from database import db

class UsuarioRepository():
    @staticmethod
    def consulta_tudo():
        return Usuario.query.order_by(Usuario.id).all()



    @staticmethod
    def consulta_um(usuario_id):
        return Usuario.query.filter_by(id=usuario_id).first()



    @staticmethod
    def pesquisa_email(email):
        usuario = Usuario.query.filter_by(email=email).first()
        return usuario



    @staticmethod
    def cadastrar_usuario(dados):
        usuario = Usuario(
            nome=dados["nome"],
            email=dados["email"],
            setor=dados["setor"]
        )

        db.session.add(usuario)
        db.session.commit()

        return usuario



    @staticmethod
    def atualizar_usuario(id, dados):
        usuario = Usuario.query.filter_by(id=id).first()

        if not usuario:
            return None

        usuario.nome = dados["nome"]
        usuario.email = dados["email"]
        usuario.setor = dados["setor"]

        db.session.commit()

        return usuario



    @staticmethod
    def excluir_usuario(id):
        usuario = Usuario.query.filter_by(id=id).first()

        if not usuario:
            return None
        
        db.session.delete(usuario)
        db.session.commit()

        return usuario



    @staticmethod
    def ativar_usuario(id):
        usuario = Usuario.query.filter_by(id=id).first()
        if not usuario:
            return None
        usuario.ativo = True
        db.session.commit()
        return usuario


    @staticmethod
    def desativar_usuario(id):
        usuario = Usuario.query.filter_by(id=id).first()
        if not usuario:
            return None
        usuario.ativo = False
        db.session.commit()
        return usuario


    @staticmethod
    def conta_total_usuarios():
        return Usuario.query.count()