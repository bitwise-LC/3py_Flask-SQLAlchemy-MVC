from flask import Blueprint
from controllers.controllers import AlunoController

aluno_bp = Blueprint("aluno_bp", __name__)

aluno_bp.add_url_rule('/', view_func=AlunoController.index, methods=['GET'])
aluno_bp.add_url_rule('/alunos', view_func=AlunoController.listar, methods=['GET'])
aluno_bp.add_url_rule('/alunos', view_func=AlunoController.cadastrar, methods=["POST"])