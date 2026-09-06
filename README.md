# 📊 Pipeline de Dados para Gestão de Incidentes de TI

Projeto de laboratório para estudo de **Engenharia de Dados** com foco em construção de pipelines ETL completos.

---

## 🎯 Objetivo

Construir um pipeline de dados **end-to-end** capaz de:
- ✅ Gerar e processar dados de incidentes de TI
- ✅ Validar qualidade dos dados
- ✅ Padronizar informações com tabelas de referência
- ✅ Armazenar dados em banco relacional
- ✅ Prover dados para análises e visualizações

---

## 🏗️ Arquitetura do Projeto

Fluxo principal do pipeline:

```
Dados Brutos → Validação → Transformação → Banco SQLite → Análises
```

**Etapas:**
1. **Geração**: Criar dados fictícios de incidentes
2. **Validação**: Verificar qualidade e conformidade
3. **Transformação**: Normalizar com tabelas de referência + calcular métricas
4. **Armazenamento**: Persistir em SQLite
5. **Análise**: Visualizações no Power BI (próxima fase)

---

## 📁 Estrutura do Projeto

```
etl-incidentes-ti/
├── src/
│   ├── generate_data.py       # Funções para gerar dados fictícios
│   ├── validate_data.py       # Validações de campos e regras
│   ├── transform_data.py      # Transformações e mapeamentos
│   ├── database.py            # Conexão e operações com SQLite
│   └── main.py                # Orquestração do pipeline
├── banco.db                   # Banco de dados SQLite (gerado ao executar)
├── README.md
└── .gitignore
```

---

## 🚀 Tecnologias

- **Python 3.x** - Linguagem principal
- **SQLite** - Banco de dados leve e portável
- **SQL** - Queries e criação de tabelas
- **Git / GitHub** - Controle de versão
- **Power BI** - Visualizações (próxima fase)

---

## 📖 Como Executar

### Pré-requisitos
- Python 3.x instalado
- Git instalado

### Passos

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Lais-Ribeiro/etl-incidentes-ti.git
   cd etl-incidentes-ti
   ```

2. **Execute o pipeline:**
   ```bash
   python src/main.py
   ```

3. **Resultado:**
   - Banco `banco.db` será criado automaticamente
   - 15 incidentes processados e armazenados
   - Mensagem de sucesso será exibida

---

## 📚 Módulos Principais

### `generate_data.py`
Gera dados fictícios de incidentes com atributos aleatórios:
- ID do incidente (INC000001, INC000002, ...)
- Data de abertura e fechamento
- Sistema afetado, categoria, severidade
- Responsável e descrição

### `validate_data.py`
Valida cada campo segundo regras de negócio:
- Campos obrigatórios: id_incidente, data_abertura, sistema, status, data_fechamento
- Campos opcionais: categoria, severidade, responsável, descrição, prioridade
- Verificações: formato, valores permitidos, integridade de datas

### `transform_data.py`
Normaliza dados e calcula métricas:
- Mapeamento: texto → IDs (tabelas de referência)
- Cálculo: `tempo_resolucao_dias` = diferença entre datas
- Cópia segura dos dados com `.copy()`

### `database.py`
Gerencia banco SQLite:
- `conectar_banco()`: Abre/cria conexão
- `criar_tabela()`: Estrutura e cria tabelas
- `inserir_incidentes()`: Persiste dados com tratamento de NULL

### `main.py`
Orquestra todo o pipeline:
- `executar_pipeline(quantidade)`: Fluxo completo (gerar → validar → transformar)
- `separar_validos_invalidos()`: Segrega dados de qualidade
- Integração com banco de dados

---

## 🗺️ Roadmap

- [x] Gerar dados fictícios de incidentes
- [x] Validar e tratar a qualidade dos dados
- [x] Padronizar informações com tabelas de referência
- [x] Carregar dados em banco SQLite
- [ ] Criar indicadores e visualizações no Power BI
- [ ] Melhorar tratamento de dados inválidos (logging)
- [ ] Adicionar testes unitários (teste.py)
- [ ] Normalizar schema (tabelas dimensionais)

---

## 🎓 Aprendizados

**Python:**
- Funções, loops, dicionários e listas
- Tratamento de valores nulos (None)
- F-strings para formatação dinâmica
- Padrão singular/plural (função + funções)

**Engenharia de Dados:**
- Conceito de pipeline ETL
- Validação de qualidade de dados
- Normalização e tabelas de referência
- Tratamento de valores nulos em SQL

**Banco de Dados:**
- Conexão e operações com SQLite
- CREATE TABLE com tipos de dados
- INSERT com aspas (TEXT vs números)
- Commit e transações

**Git:**
- Status, add, commit, push
- Mensagens descritivas
- Controle de versão colaborativo

---

## 📝 Autor

Lais Ribeiro  
[GitHub](https://github.com/Lais-Ribeiro)

---

**Status:** 🚧 Em desenvolvimento - Fase de armazenamento completa. Próxima: Análises e Power BI.
