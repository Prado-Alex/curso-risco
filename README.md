# Pacote inicial: curso-risco

Projeto mínimo para você entender como o Quarto funciona com o VS Code e com notebooks `.ipynb`. Ele contém um capítulo de teste (`capitulos/00_teste_quarto.ipynb`) que usa todos os recursos que os capítulos reais vão usar.

## O que há aqui

```
curso-risco/
├── _quarto.yml              configuração do livro (capítulos, idioma, tema)
├── index.qmd                página inicial (substitua pelo seu)
├── referencias.bib          bibliografia (os 3 livros-base, a conferir)
├── requirements.txt         bibliotecas Python
├── environment.yml          ambiente conda (usa o requirements.txt)
├── capitulos/
│   └── 00_teste_quarto.ipynb   capítulo de teste (não faz parte do curso)
├── scripts/
│   └── preparar_taiwan.py      prepara a base do Módulo 1 (use depois)
├── dados/                   bases preparadas
├── dados_brutos/            arquivos baixados, sem alterações
└── .vscode/extensions.json  extensões recomendadas
```

## 1. Preparar o ambiente Python

**Com conda:**

```bash
conda env create -f environment.yml
conda activate curso-risco
```

**Com venv:**

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Instalar o Quarto e abrir no VS Code

1. Instale o Quarto (quarto.org, seção "Get Started") e confira com `quarto --version`.
2. No VS Code, use **File > Open Folder** e abra a pasta `curso-risco` inteira. Aceite as extensões recomendadas (Quarto, Python e Jupyter).
3. Abra o terminal integrado (`` Ctrl+` ``) e **ative o ambiente** do passo 1. O Quarto usa o Python do ambiente ativo.
4. Rode `quarto check jupyter`. Ele deve listar o seu Python e um kernel chamado `python3`.
5. Abra `capitulos/00_teste_quarto.ipynb`. No canto superior direito, clique em **Select Kernel** e escolha o ambiente `curso-risco` (ou `.venv`).

## 3. Primeira compilação

Há dois jeitos de trabalhar, e é aqui que o Quarto difere do `nbconvert`.

**Jeito 1: o Quarto executa tudo (recomendado para o resultado final).**

```bash
quarto render --execute
```

Executa todos os notebooks do zero e grava o livro em `_livro/index.html`. Abra esse arquivo no navegador.

**Jeito 2: você executa no VS Code e o Quarto só formata (bom para escrever).**

1. No notebook, clique em **Run All** e salve (os resultados ficam gravados no `.ipynb`).
2. Em outro terminal, rode `quarto preview`. O navegador abre o livro e atualiza sozinho a cada vez que você salva o notebook.

Para compilar só um capítulo: `quarto render capitulos/00_teste_quarto.ipynb --execute`.

### Diferenças em relação ao nbconvert

| | `jupyter nbconvert` | Quarto |
|---|---|---|
| Unidade | 1 notebook vira 1 arquivo | 1 projeto vira 1 livro com menu |
| Configuração | opções na linha de comando | `_quarto.yml` |
| Execução | só com `--execute` | para `.ipynb`, só com `--execute`; sem a opção, usa os resultados gravados |
| Referências cruzadas e citações | não tem | `@fig-nome`, `@def-nome`, `[@chave]` |
| Opções por célula | tags e metadados | linhas `#\|` no topo da célula de código |

## 4. O que cada recurso do capítulo de teste faz

- **`# Título`** na primeira célula: título do capítulo no menu.
- **`#| label: fig-...` e `#| fig-cap: "..."`**: numeram a figura e permitem citá-la com `@fig-...`.
- **`::: {#def-media}`**: caixa de definição numerada automaticamente.
- **`[@bussab2010, p. 00]`**: citação que busca a referência em `referencias.bib`.
- **`::: {.panel-tabset}`**: abas (usadas no padrão fórmula, biblioteca e conferência).
- **`::: {.callout-note}`**: caixa de destaque.
- **`Markdown(f"...")`**: frase montada com resultados calculados.

## 5. Pontos a validar no primeiro teste

Estes pontos seguem a documentação do Quarto, mas não pude executar o Quarto no ambiente em que preparei o pacote. Confira:

- O capítulo aparece no menu e o HTML sai em `_livro/`.
- Os resultados aparecem com `quarto render --execute`.
- As **abas com código** funcionam. Se não funcionarem, troque `::: {.panel-tabset}` por três subseções comuns com os mesmos títulos.
- A lista de referências aparece ao final do capítulo e os rótulos saem em português ("Figura", "Tabela", "Definição").

O código Python do notebook e o script `preparar_taiwan.py` foram executados e testados (o script, com arquivos sintéticos que imitam os dois formatos da base, o da UCI e o do Kaggle).

## 6. Problemas comuns

- **"Jupyter not found" ou kernel não encontrado:** ative o ambiente, rode `pip install jupyter ipykernel` e depois `python -m ipykernel install --user`.
- **Página sem gráficos ou tabelas:** faltou `--execute` (ou o Run All antes do `preview`).
- **Resultado desatualizado:** a pasta `_freeze/` guarda resultados já executados (`freeze: auto`). Para forçar a reexecução, apague a subpasta do capítulo dentro de `_freeze/`.
- **Versionamento:** versione `_freeze/`, mas não versione `_livro/`, `.quarto/` nem `dados_brutos/` (já está no `.gitignore`).

## 7. Do teste ao curso

1. Em `_quarto.yml`, remova o Módulo 0 e liste os capítulos reais.
2. Substitua `index.qmd` pelo seu.
3. Baixe a base de Taiwan na página da UCI para `dados_brutos/` (**confira a licença vigente antes de redistribuir**) e rode `python scripts/preparar_taiwan.py`. O script ainda não foi testado com o arquivo real; compare as saídas com a documentação da base.
4. Cada capítulo novo é um `.ipynb` em `capitulos/`, com `# Título` na primeira célula, listado no `_quarto.yml`.
5. Antes de publicar, confira autores, edição e editora das entradas de `referencias.bib` no exemplar físico.
