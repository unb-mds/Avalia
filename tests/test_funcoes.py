# Arquivo: tests/test_funcoes.py
import pytest
from collections import Counter
import datetime as dt

# Importa as funções REAIS do seu script
# (Renomeie aval-mds.py -> aval_mds.py para isto funcionar)
try:
    from aval_mds import (
        clamp01,
        text_nontrivial,
        oss_signal_score,
        issue_type_diversity_score,
        extract_co_authors_from_commit
    )
except ImportError:
    print("ERRO: Renomeie 'aval-mds.py' para 'aval_mds.py' para os testes rodarem.")
    # Se não puder renomear, copie as funções para cá para testar.

# -------------------------------------------------
# 5 Testes Unitários (para o Grupo 02)
# -------------------------------------------------

# Teste 1: Para a função clamp01(x)
def test_clamp01():
    assert clamp01(1.5) == 1.0  # Testa o limite superior
    assert clamp01(-0.5) == 0.0 # Testa o limite inferior
    assert clamp01(0.7) == 0.7  # Testa um valor dentro

# Teste 2: Para a função text_nontrivial(s: str)
def test_text_nontrivial():
    assert text_nontrivial("Mensagem longa e boa") == True
    assert text_nontrivial(None) == False
    assert text_nontrivial("Curta") == False # Menos de 10 chars
    assert text_nontrivial("          ") == False # Só espaços

# Teste 3: Para a função oss_signal_score(signals: dict)
def test_oss_signal_score():
    # Teste com 3 de 4 sinais verdadeiros (score = 3/4 = 0.75)
    signals = {"has_readme": True, "has_license": True, "has_tests": True, "has_workflows": False}
    assert oss_signal_score(signals) == 0.75
    
    # Teste com 0 de 4 sinais (score = 0/4 = 0.0)
    signals_vazio = {"has_readme": False, "has_license": False, "has_tests": False, "has_workflows": False}
    assert oss_signal_score(signals_vazio) == 0.0

# Teste 4: Para a função issue_type_diversity_score(counter: Counter)
def test_issue_type_diversity_score():
    # Teste com 2 de 4 tipos de issues (score = 2/4 = 0.5)
    counter = Counter()
    counter["tecnica"] = 5
    counter["gestao"] = 2
    assert issue_type_diversity_score(counter) == 0.5

# Teste 5: Para a função extract_co_authors_from_commit(message: str)
def test_extract_co_authors_from_commit():
    # Teste com um co-autor
    msg = """
    feat: Adiciona nova feature
    
    Isso corrige o bug #123.
    
    Co-authored-by: Maria Silva <maria.silva@users.noreply.github.com>
    """
    assert extract_co_authors_from_commit(msg) == ["maria.silva"]
    
    # Teste sem co-autores
    msg_simples = "fix: Corrige bug"
    assert extract_co_authors_from_commit(msg_simples) == []
