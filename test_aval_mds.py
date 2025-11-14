"""
Testes unitários para aval-mds.py
Squad 01 - Métodos e Desenvolvimento de Software
"""

import unittest
import datetime as dt
from collections import Counter
from unittest.mock import Mock

# Import das funções do arquivo principal
# Se necessário, ajustar o import baseado na estrutura do projeto
import sys
import os
import importlib.util

# Carregar módulo com hífens no nome
spec = importlib.util.spec_from_file_location("aval_mds", os.path.join(os.path.dirname(__file__), "aval-mds.py"))
aval_mds = importlib.util.module_from_spec(spec)
spec.loader.exec_module(aval_mds)

# Importar as funções necessárias
clamp01 = aval_mds.clamp01
week_index = aval_mds.week_index
safe_login = aval_mds.safe_login
text_nontrivial = aval_mds.text_nontrivial
extract_co_authors_from_commit = aval_mds.extract_co_authors_from_commit
fulfill_ratio = aval_mds.fulfill_ratio
issue_type_diversity_score = aval_mds.issue_type_diversity_score


class TestClamp01(unittest.TestCase):
    """Testes para a função clamp01 que limita valores entre 0 e 1"""
    
    def test_valor_dentro_do_intervalo(self):
        """Testa valor já dentro do intervalo [0,1]"""
        self.assertEqual(clamp01(0.5), 0.5)
    
    def test_valor_acima_do_limite(self):
        """Testa valor acima de 1 deve retornar 1"""
        self.assertEqual(clamp01(1.5), 1.0)
        self.assertEqual(clamp01(100), 1.0)
    
    def test_valor_abaixo_do_limite(self):
        """Testa valor abaixo de 0 deve retornar 0"""
        self.assertEqual(clamp01(-0.5), 0.0)
        self.assertEqual(clamp01(-100), 0.0)
    
    def test_valores_limite(self):
        """Testa valores exatos dos limites"""
        self.assertEqual(clamp01(0), 0.0)
        self.assertEqual(clamp01(1), 1.0)


class TestWeekIndex(unittest.TestCase):
    """Testes para cálculo de índice de semana"""
    
    def test_mesma_semana(self):
        """Testa data na mesma semana inicial"""
        since = dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc)
        date = dt.datetime(2024, 1, 3, tzinfo=dt.timezone.utc)
        self.assertEqual(week_index(date, since), 0)
    
    def test_primeira_semana_completa(self):
        """Testa primeira semana após a inicial (dias 7-13)"""
        since = dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc)
        date = dt.datetime(2024, 1, 8, tzinfo=dt.timezone.utc)
        self.assertEqual(week_index(date, since), 1)
    
    def test_segunda_semana(self):
        """Testa segunda semana (dias 14-20)"""
        since = dt.datetime(2024, 1, 1, tzinfo=dt.timezone.utc)
        date = dt.datetime(2024, 1, 15, tzinfo=dt.timezone.utc)
        self.assertEqual(week_index(date, since), 2)
    
    def test_data_antes_do_inicio(self):
        """Testa data anterior ao início (deve retornar 0 por max(0, ...))"""
        since = dt.datetime(2024, 1, 10, tzinfo=dt.timezone.utc)
        date = dt.datetime(2024, 1, 5, tzinfo=dt.timezone.utc)
        self.assertEqual(week_index(date, since), 0)


class TestSafeLogin(unittest.TestCase):
    """Testes para extração segura de login de usuário"""
    
    def test_usuario_valido(self):
        """Testa extração de login de usuário válido"""
        user_mock = Mock()
        user_mock.login = "GitHubUser123"
        self.assertEqual(safe_login(user_mock), "githubuser123")
    
    def test_usuario_none(self):
        """Testa comportamento com usuário None"""
        self.assertIsNone(safe_login(None))
    
    def test_usuario_sem_login(self):
        """Testa usuário sem atributo login"""
        user_mock = Mock(spec=[])  # Mock sem atributo login
        result = safe_login(user_mock)
        self.assertEqual(result, "")
    
    def test_lowercase_conversion(self):
        """Testa conversão para minúsculas"""
        user_mock = Mock()
        user_mock.login = "CamelCaseUser"
        self.assertEqual(safe_login(user_mock), "camelcaseuser")


class TestTextNontrivial(unittest.TestCase):
    """Testes para validação de texto não trivial"""
    
    def test_texto_longo_valido(self):
        """Testa texto suficientemente longo (>= 10 chars)"""
        self.assertTrue(text_nontrivial("Este é um texto válido"))
    
    def test_texto_curto_invalido(self):
        """Testa texto muito curto (< 10 chars)"""
        self.assertFalse(text_nontrivial("curto"))
    
    def test_texto_vazio(self):
        """Testa string vazia"""
        self.assertFalse(text_nontrivial(""))
    
    def test_texto_none(self):
        """Testa valor None"""
        self.assertFalse(text_nontrivial(None))
    
    def test_texto_apenas_espacos(self):
        """Testa texto apenas com espaços"""
        self.assertFalse(text_nontrivial("          "))
    
    def test_texto_exatamente_10_chars(self):
        """Testa texto com exatamente 10 caracteres (limite)"""
        self.assertTrue(text_nontrivial("1234567890"))


class TestExtractCoAuthors(unittest.TestCase):
    """Testes para extração de co-autores de commits"""
    
    def test_um_coautor(self):
        """Testa extração de um único co-autor"""
        msg = "Fix bug\n\nCo-authored-by: John Doe <john@example.com>"
        authors = extract_co_authors_from_commit(msg)
        self.assertIn("john", authors)
    
    def test_multiplos_coautores(self):
        """Testa extração de múltiplos co-autores"""
        msg = """Implement feature
        
Co-authored-by: Alice <alice@github.com>
Co-authored-by: Bob Smith <bob@example.com>"""
        authors = extract_co_authors_from_commit(msg)
        self.assertIn("alice", authors)
        self.assertIn("bob", authors)
    
    def test_sem_coautores(self):
        """Testa commit sem co-autores"""
        msg = "Simple commit message"
        authors = extract_co_authors_from_commit(msg)
        self.assertEqual(len(authors), 0)
    
    def test_coautor_case_insensitive(self):
        """Testa que Co-Authored-By funciona em qualquer case"""
        msg = "Fix\n\nCo-Authored-By: User <user@mail.com>"
        authors = extract_co_authors_from_commit(msg)
        self.assertGreater(len(authors), 0)
    
    def test_mensagem_vazia(self):
        """Testa mensagem de commit vazia"""
        authors = extract_co_authors_from_commit("")
        self.assertEqual(len(authors), 0)


class TestFulfillRatio(unittest.TestCase):
    """Testes para cálculo de taxa de cumprimento de metas"""
    
    def test_meta_cumprida(self):
        """Testa quando meta é 100% cumprida"""
        result = fulfill_ratio(total=10, weeks=5, target_per_week=2)
        self.assertEqual(result, 1.0)
    
    def test_meta_parcialmente_cumprida(self):
        """Testa cumprimento parcial da meta"""
        result = fulfill_ratio(total=5, weeks=5, target_per_week=2)
        self.assertEqual(result, 0.5)
    
    def test_meta_excedida(self):
        """Testa quando meta é superada (deve retornar 1.0)"""
        result = fulfill_ratio(total=20, weeks=5, target_per_week=2)
        self.assertEqual(result, 1.0)
    
    def test_zero_semanas(self):
        """Testa com zero semanas (edge case)"""
        result = fulfill_ratio(total=10, weeks=0, target_per_week=2)
        self.assertEqual(result, 0.0)
    
    def test_target_zero(self):
        """Testa com target zero (deve retornar 1.0)"""
        result = fulfill_ratio(total=5, weeks=5, target_per_week=0)
        self.assertEqual(result, 1.0)


class TestIssueTypeDiversityScore(unittest.TestCase):
    """Testes para score de diversidade de tipos de issue"""
    
    def test_todos_os_tipos(self):
        """Testa quando há todos os 4 tipos de issues"""
        counter = Counter({
            "tecnica": 5,
            "documentacao": 3,
            "devops": 2,
            "gestao": 1
        })
        self.assertEqual(issue_type_diversity_score(counter), 1.0)
    
    def test_dois_tipos(self):
        """Testa com 2 tipos de issues (50%)"""
        counter = Counter({
            "tecnica": 5,
            "documentacao": 3,
            "devops": 0,
            "gestao": 0
        })
        self.assertEqual(issue_type_diversity_score(counter), 0.5)
    
    def test_um_tipo(self):
        """Testa com apenas 1 tipo de issue (25%)"""
        counter = Counter({
            "tecnica": 10,
            "documentacao": 0,
            "devops": 0,
            "gestao": 0
        })
        self.assertEqual(issue_type_diversity_score(counter), 0.25)
    
    def test_nenhum_tipo(self):
        """Testa counter vazio"""
        counter = Counter()
        self.assertEqual(issue_type_diversity_score(counter), 0.0)


# Executar testes
if __name__ == '__main__':
    # Executar com verbosidade
    unittest.main(verbosity=2)