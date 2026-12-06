# Estatística e Ciência de Dados Aplicadas ao Risco Bancário

Um livro digital interativo que ensina **Estatística (descritiva e inferencial) e Ciência de Dados aplicadas ao risco de crédito**, do primeiro conceito até a construção de um modelo de *credit scoring*. Cada tópico é apresentado em três camadas: a **definição formal**, com citação direta da obra de referência; a **tradução didática**, que explica a intuição sem jargão; e a **implementação em Python**, aplicada a dados reais de crédito.

O curso é conduzido por uma história: o **Banco Data Driven**, instituição fictícia, e analistas que assumem, a cada módulo, um novo desafio do Comitê de Crédito. A história é inventada, mas os dados são reais.

> **Status:** em desenvolvimento. O Módulo 1 está em construção; os demais estão planejados.

## O que você vai encontrar

| Módulo | Tema | Situação |
|:---:|:---|:---|
| 1 | Estatística descritiva e anatomia dos dados | em construção |
| 2 | Probabilidade e variáveis aleatórias | planejado |
| 3 | Amostragem e estimação | planejado |
| 4 | Inferência e testes de hipóteses | planejado |
| 5 | Modelagem estatística e regressão | planejado |

Cada capítulo segue a mesma estrutura: objetivos de aprendizagem, uma cena de negócio, um exemplo feito à mão, a definição formal, a tradução didática, a implementação em Python, a leitura dos resultados, as armadilhas e limitações, e exercícios com gabarito.

## Para quem é

Para quem quer aprender estatística aplicada a crédito, com rigor e com contexto de negócio. São suficientes matemática de ensino médio e curiosidade. Conhecimento prévio de Python ajuda, mas não é exigido: o código começa simples e é introduzido gradualmente.

## Como executar localmente

### Requisitos

- [Python](https://www.python.org/) 3.12
- [Quarto](https://quarto.org/docs/get-started/)
- [Git](https://git-scm.com/)

### Passo a passo

1. **Clone o repositório e entre na pasta:**

   ```bash
   git clone https://github.com/Prado-Alex/curso-risco.git
   cd curso-risco
   ```

2. **Crie e ative um ambiente virtual, e instale as bibliotecas:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Obtenha os dados** (veja a seção seguinte) e prepare-os:

   ```bash
   python scripts/preparar_taiwan.py
   ```

4. **Compile o livro:**

   ```bash
   quarto render --execute
   ```

   O HTML é gerado na pasta `_livro/`. Para acompanhar as mudanças enquanto escreve ou estuda, use `quarto preview`.

## Dados

Os dados **não são redistribuídos** neste repositório. Cada base tem a sua própria licença e os seus termos de uso, descritos na página de origem, e você deve consultá-los antes de usar a base.

O Módulo 1 usa a base *Default of Credit Card Clients* (UCI Machine Learning Repository), que descreve clientes de cartão de crédito de um emissor de Taiwan, em 2005. Para usá-la:

1. Baixe o arquivo na página da base e salve-o na pasta `dados_brutos/`.
2. Rode `python scripts/preparar_taiwan.py`. O script renomeia as colunas para o português, decodifica as categorias e separa uma parte dos clientes para validação, com semente fixa, gravando os resultados em `dados/`.

Cada módulo traz uma **Nota de origem** que informa de onde vêm os dados, o que representam e quais são as suas limitações.

## Estrutura do projeto

```
curso-risco/
├── _quarto.yml          configuração do livro
├── index.qmd            apresentação do curso
├── referencias.bib      bibliografia
├── requirements.txt     bibliotecas Python
├── capitulos/           um notebook (.ipynb) por capítulo
├── scripts/             preparação dos dados
├── dados/               bases preparadas (não versionadas)
├── dados_brutos/        arquivos originais (não versionados)
└── _freeze/             resultados já executados, usados na compilação
```

## Bibliografia de referência

A notação e os conceitos teóricos fundamentam-se nas obras abaixo. Os capítulos citam trechos curtos delas, com autor, ano e página, para fins de estudo.

- Bussab, W. O.; Morettin, P. A. (2010). *Estatística Básica*.
- Triola, M. F. (2017). *Introdução à Estatística*.
- Fávero, L. P.; Belfiore, P. (2017). *Manual de Análise de Dados*.

<!-- PROVISÓRIO: conferir autores, ordem, edição e editora de cada obra e igualar ao referencias.bib. -->

## Sugestões e correções

Encontrou um erro, uma explicação confusa ou uma ideia para melhorar o material? Abra uma [*issue*](https://github.com/Prado-Alex/curso-risco/issues) descrevendo o capítulo e o trecho.

## Aviso

Este é um material didático. Os modelos e as decisões apresentados servem para aprender estatística e não substituem as políticas de crédito, a regulação e a governança de modelos de uma instituição real.

## Licença

A definir. Até a escolha de uma licença, todos os direitos permanecem reservados ao autor.

<!-- PROVISÓRIO: escolher uma licença para o texto (por exemplo, uma Creative Commons) e outra para o código (por exemplo, MIT) antes de tornar o repositório público. -->

## Autor

[@Prado-Alex](https://github.com/Prado-Alex)