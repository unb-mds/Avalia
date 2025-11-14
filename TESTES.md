# Testes Unitários - Squad 01

## 📋 Descrição

Implementação de testes unitários automatizados para o sistema Avalia.

## 🎯 Objetivo

Garantir a qualidade e confiabilidade das funções críticas do sistema através de testes automatizados.

## 🧪 Funções Testadas

### 1. `clamp01(x)`
- **Propósito:** Limitar valores numéricos entre 0 e 1
- **Testes:** 4 casos (valores dentro, acima, abaixo e nos limites)

### 2. `week_index(date, since_dt)`
- **Propósito:** Calcular índice de semana a partir de uma data base
- **Testes:** 4 casos (mesma semana, semanas subsequentes, data anterior)

### 3. `safe_login(user)`
- **Propósito:** Extrair login de usuário GitHub de forma segura
- **Testes:** 4 casos (usuário válido, None, sem atributo, conversão)

### 4. `text_nontrivial(text)`
- **Propósito:** Validar se texto tem conteúdo significativo (>= 10 chars)
- **Testes:** 6 casos (longo, curto, vazio, None, espaços, limite)

### 5. `extract_co_authors_from_commit(msg)`
- **Propósito:** Extrair co-autores de mensagens de commit
- **Testes:** 5 casos (um/múltiplos autores, sem autores, case insensitive)

### 6. `fulfill_ratio(total, weeks, target_per_week)`
- **Propósito:** Calcular taxa de cumprimento de metas semanais
- **Testes:** 5 casos (meta cumprida, parcial, excedida, edge cases)

### 7. `issue_type_diversity_score(counter)`
- **Propósito:** Calcular score de diversidade de tipos de issues
- **Testes:** 4 casos (todos tipos, alguns tipos, nenhum, vazio)

## 📊 Estatísticas

- **Total de testes:** 32
- **Cobertura mínima exigida:** 5 testes ✅
- **Frameworks:** unittest, pytest

## 🚀 Como Executar

### Pré-requisitos
```bash
pip install -r requirements.txt
```

### Executar testes
```bash
# Com pytest (recomendado)
python -m pytest test_aval_mds.py -v

# Com unittest
python test_aval_mds.py

# Com relatório de cobertura
python -m pytest test_aval_mds.py --cov=aval_mds --cov-report=html
```

### Executar testes específicos
```bash
# Apenas uma classe de teste
python -m pytest test_aval_mds.py::TestClamp01 -v

# Apenas um teste específico
python -m pytest test_aval_mds.py::TestClamp01::test_valor_dentro_do_intervalo -v
```

## 📁 Estrutura de Arquivos

```
.
├── aval_mds.py              # Código principal
├── test_aval_mds.py         # Testes unitários
├── requirements.txt         # Dependências
├── .env                     # Variáveis de ambiente (não commitado)
├── .gitignore              # Arquivos ignorados pelo git
└── TESTES.md               # Esta documentação
```

## 🔐 Configuração

### Arquivo `.env`
```bash
GH_TOKEN=seu_token_github
OPENAI_API_KEY=sua_chave_openai
```

**Importante:** O arquivo `.env` está no `.gitignore` e não deve ser commitado.

## ✅ Critérios de Aceitação

- [x] Mínimo de 5 testes implementados
- [x] Testes executam sem erros
- [x] Código continua funcionando sem OpenAI (fallback implementado)
- [x] Documentação completa
- [x] Arquivo .env configurado corretamente

## 👥 Squad 01

- **Integrantes:** [Adicionar nomes aqui]
- **Data:** 2025-01-14
- **Disciplina:** Métodos e Desenvolvimento de Software