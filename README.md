# 📊 Pipeline de Dados para Gestão de Incidentes de TI

Pipeline ETL que gera, valida, transforma e armazena incidentes de TI, e entrega os dados prontos para análise em um painel no Power BI.

![Painel de Gestão de Incidentes de TI](imagens/painel.png)

> Todos os dados são **fictícios**, gerados pelo próprio projeto. Os números demonstram o painel e não representam uma operação real.

---

## 🎯 O problema

Uma operação de TI registra muitos incidentes, mas uma lista de chamados não responde às perguntas de quem precisa decidir:

- Os incidentes estão sendo resolvidos no prazo?
- Qual sistema e qual categoria concentram mais problemas?
- O que está parado há mais tempo e precisa de atenção agora?

Este projeto percorre o caminho completo, do dado bruto até o painel que responde a essas perguntas.

---

## 🏗️ Arquitetura

```
Geração → Validação → Transformação → SQLite → CSV → Power BI
              ↓
      Log dos inválidos
```

| Etapa | O que acontece |
|---|---|
| **Geração** | Cria 1.000 incidentes fictícios, distribuídos em um ano |
| **Validação** | Confere cada campo e registra em log o que foi rejeitado e por quê |
| **Transformação** | Converte textos em IDs e calcula o tempo de resolução |
| **Armazenamento** | Grava em SQLite, em modelo estrela |
| **Exportação** | Gera um CSV por tabela |
| **Análise** | Painel no Power BI com medidas em DAX |

---

## ⭐ Modelo de dados

Modelo estrela, com uma tabela fato (`incidentes`) e seis dimensões.

![Modelo estrela no Power BI](imagens/modelo.png)

---

## 📈 O que o painel mostra

- **Indicadores:** total de incidentes, em aberto, tempo médio, % resolvido no prazo e críticos
- **Prazo por severidade:** comparado com a meta de 80%, com cor automática para o que está abaixo
- **Mapa de calor:** cruzamento entre sistema e categoria
- **Incidentes em aberto há mais tempo:** lista para priorizar o atendimento
- **Filtros:** período, sistema e severidade

**Prazos definidos para o projeto:** Crítica 1 dia, Alta 2 dias, Média 5 dias e Baixa 10 dias.

### Exemplo de leitura

- **73,7%** dos incidentes foram resolvidos no prazo, abaixo da meta de 80%.
- Só a severidade **Crítica** cumpre a meta. A **Baixa** tem o pior resultado, com 67,5%.
- Há um incidente **crítico em aberto há 21 dias**, que deveria ser o primeiro da fila.

---

## 🧠 Decisões técnicas

**Dados com regras de negócio.** Na primeira versão, o tempo de resolução era totalmente aleatório e alguns incidentes levavam quase um ano. O gerador passou a respeitar um tempo máximo por severidade, e incidentes com mais de 30 dias são sempre resolvidos.

**Log dos dados rejeitados.** O pipeline descartava registros inválidos sem dizer o motivo. Agora o `pipeline.log` registra o incidente e o campo que falhou. Foi esse log que apontou uma divergência de texto entre a geração e a validação.

**Uma função para todas as dimensões.** As funções de cada tabela eram quase iguais. Foram substituídas por `criar_dimensao()` e `inserir_dimensao()`, que servem para qualquer dimensão.

**Números conferidos.** O total por sistema no Power BI foi comparado com uma consulta SQL direto no banco.

---

## 🚀 Tecnologias

- **Python**, somente com bibliotecas nativas (`sqlite3`, `csv`, `logging`)
- **SQL** e **SQLite**
- **Power BI** e **DAX**
- **Git** e **GitHub**

---

## 📁 Estrutura do projeto

```
etl-incidentes-ti/
├── src/
│   ├── generate_data.py       # Gera os incidentes fictícios
│   ├── validate_data.py       # Valida cada campo
│   ├── transform_data.py      # Mapeia IDs e calcula métricas
│   ├── database.py            # Cria e preenche as tabelas no SQLite
│   ├── export_data.py         # Exporta as tabelas para CSV
│   └── main.py                # Executa o pipeline completo
├── dados/                     # Tabelas exportadas em CSV
├── design/                    # Fundo e tema do painel
├── imagens/                   # Imagens deste README
├── painel_incidentes.pbix     # Painel do Power BI
├── README.md
└── LICENSE
```

---

## 📖 Como executar

**Pré-requisitos:** Python 3 e Git. Para abrir o painel, Power BI Desktop.

1. Clone o repositório:

   ```bash
   git clone https://github.com/Lais-Ribeiro/etl-incidentes-ti.git
   cd etl-incidentes-ti
   ```

2. Execute o pipeline:

   ```bash
   python src/main.py
   ```

   No Windows, se o comando `python` não for encontrado, use `py src/main.py`.

3. O resultado:
   - `banco.db` com as sete tabelas
   - Um arquivo CSV por tabela, na pasta `dados/`
   - `pipeline.log` com os registros inválidos, quando houver

4. Abra o `painel_incidentes.pbix` no Power BI Desktop. O painel já abre com os dados salvos.

> A cada execução, novos dados são sorteados e os números mudam. Para atualizar o painel, aponte a fonte de dados do Power BI para a sua pasta `dados/` e clique em **Atualizar**.

---

## 🗺️ Próximos passos

- [x] Gerar dados fictícios com regras de negócio
- [x] Validar os dados e registrar os inválidos em log
- [x] Modelar em estrela no SQLite
- [x] Exportar as tabelas para CSV
- [x] Criar o painel no Power BI
- [ ] Adicionar testes unitários
- [ ] Agendar a execução do pipeline

---

## 👩‍💻 Autora

**Lais Ribeiro**

[GitHub](https://github.com/Lais-Ribeiro) · [LinkedIn](https://www.linkedin.com/in/lais-ribeiro1)