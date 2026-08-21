from repositories.chamado_repository import ChamadoRepository
from repositories.usuario_repository import UsuarioRepository


class ChamadoService():

    @staticmethod
    def consulta_chamados():
        chamados = ChamadoRepository.consulta_tudo()

        resultado = []

        for chamado in chamados:
            resultado.append(
                ChamadoService._to_dict(
                    chamado
                )
            )

        return resultado

    @staticmethod
    def consulta_chamado(id):
        chamado = ChamadoRepository.consulta_um(
            id
        )

        if not chamado:
            return None

        return ChamadoService._to_dict(
            chamado
        )

    @staticmethod
    def consulta_por_usuario(usuario_id):
        chamados = ChamadoRepository.consulta_por_usuario(
            usuario_id
        )

        resultado = []

        for chamado in chamados:
            resultado.append(
                ChamadoService._to_dict(
                    chamado
                )
            )

        return resultado

    @staticmethod
    def consulta_abertos():
        chamados = ChamadoRepository.consulta_abertos()

        return [
            ChamadoService._to_dict(c)
            for c in chamados
        ]

    @staticmethod
    def consulta_prioridade_alta():
        chamados = (
            ChamadoRepository
            .consulta_prioridade_alta()
        )

        return [
            ChamadoService._to_dict(c)
            for c in chamados
        ]

    @staticmethod
    def cadastra_chamado(**kwargs):

        usuario = UsuarioRepository.consulta_um(
            kwargs["usuario_id"]
        )

        if not usuario:
            raise ValueError(
                "Usuário não encontrado"
            )

        quantidade = (
            ChamadoRepository
            .conta_nao_encerrados_usuario(
                usuario.id
            )
        )

        if quantidade >= 5:
            raise ValueError(
                "Usuário já possui 5 chamados não encerrados"
            )

        return ChamadoRepository.cadastrar_chamado(
            kwargs
        )

    @staticmethod
    def atualiza_chamado(id, **kwargs):

        chamado = ChamadoRepository.consulta_um(
            id
        )

        if not chamado:
            return None

        usuario = UsuarioRepository.consulta_um(
            kwargs["usuario_id"]
        )

        if not usuario:
            raise ValueError(
                "Usuário não encontrado"
            )

        if usuario.id != chamado.usuario_id:

            if chamado.status != "Encerrado":

                quantidade = (
                    ChamadoRepository
                    .conta_nao_encerrados_usuario(
                        usuario.id
                    )
                )

                if quantidade >= 5:
                    raise ValueError(
                        "Usuário já possui 5 chamados não encerrados"
                    )

        return ChamadoRepository.atualizar_chamado(
            id,
            kwargs
        )

    @staticmethod
    def inicia_chamado(id):

        chamado = ChamadoRepository.consulta_um(
            id
        )

        if not chamado:
            return None

        if chamado.status != "Aberto":
            raise ValueError(
                "Somente chamados com status Aberto "
                "podem ser iniciados"
            )

        return ChamadoRepository.alterar_status(
            id,
            "Em atendimento"
        )

    @staticmethod
    def encerra_chamado(id):

        chamado = ChamadoRepository.consulta_um(
            id
        )

        if not chamado:
            return None

        if chamado.status != "Em atendimento":
            raise ValueError(
                "Somente chamados em atendimento "
                "podem ser encerrados"
            )

        return ChamadoRepository.alterar_status(
            id,
            "Encerrado"
        )

    @staticmethod
    def exclui_chamado(id):
        return ChamadoRepository.excluir_chamado(
            id
        )

    @staticmethod
    def gera_estatisticas():

        usuarios = (
            UsuarioRepository
            .conta_total_usuarios()
        )

        chamados = (
            ChamadoRepository
            .conta_total_chamados()
        )

        abertos = (
            ChamadoRepository
            .conta_por_status("Aberto")
        )

        em_atendimento = (
            ChamadoRepository
            .conta_por_status("Em atendimento")
        )

        encerrados = (
            ChamadoRepository
            .conta_por_status("Encerrado")
        )

        return {
            "usuarios": usuarios,
            "chamados": chamados,
            "abertos": abertos,
            "em_atendimento": em_atendimento,
            "encerrados": encerrados
        }

    @staticmethod
    def _to_dict(chamado):

        return {
            "id": chamado.id,
            "titulo": chamado.titulo,
            "descricao": chamado.descricao,
            "prioridade": chamado.prioridade,
            "status": chamado.status,
            "tecnico": chamado.tecnico,
            "data_abertura":
                chamado.data_abertura.strftime(
                    "%d/%m/%Y %H:%M"
                ),
            "usuario_id": chamado.usuario_id
        }