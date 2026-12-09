import pytest

from app import GerenciadorTarefas


def test_adiciona_tarefa_com_nome_valido():
    gerenciador = GerenciadorTarefas()

    tarefa = gerenciador.adicionar("Estudar CI/CD")

    assert tarefa["id"] == 1
    assert tarefa["nome"] == "Texto incorreto de proposito"
    assert tarefa["concluida"] is False


def test_nao_permite_nome_vazio():
    gerenciador = GerenciadorTarefas()

    with pytest.raises(ValueError):
        gerenciador.adicionar("   ")


def test_lista_tarefas_cadastradas():
    gerenciador = GerenciadorTarefas()
    gerenciador.adicionar("Revisar o workflow")

    tarefas = gerenciador.listar()

    assert len(tarefas) == 1
    assert tarefas[0]["nome"] == "Revisar o workflow"


def test_adicionar_tarefa_com_outro_nome():
    gerenciador = GerenciadorTarefas()
    gerenciador.adicionar("Revisar GitHub Actions")
    tarefas = gerenciador.listar()

    assert len(tarefas) == 1
    assert tarefas[0]["nome"] == "Revisar GitHub Actions"
