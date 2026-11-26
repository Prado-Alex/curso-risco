"""
Prepara a base "Default of Credit Card Clients" (UCI, Taiwan, 2005) para o curso.

O que o script faz (apenas transformações mecânicas; tratamentos pedagógicos,
como lidar com códigos sem documentação, ficam no notebook do Capítulo 2):
  1. lê o arquivo bruto baixado da página da base (.csv, .xls ou .xlsx);
  2. renomeia as colunas para o português padronizado do curso;
  3. renumera os meses: 1 = mês mais recente, 6 = mais antigo;
  4. troca os códigos de sexo, escolaridade e estado civil por rótulos
     (valores sem documentação são mantidos e sinalizados, nunca descartados);
  5. separa desenvolvimento e validação (estratificado pelo alvo, semente fixa).

Como usar (a partir da raiz do projeto):
    1. baixe a base na página da UCI e salve o arquivo em dados_brutos/
       (confira a licença vigente na página antes de qualquer redistribuição);
    2. rode:  python scripts/preparar_taiwan.py

Saídas:
    dados/credito_cartoes.csv            (desenvolvimento)
    dados/credito_cartoes_validacao.csv  (validação: não abrir antes do Módulo 5)
"""

import argparse
import re
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ_PROJETO = Path(__file__).resolve().parent.parent
PASTA_BRUTOS = RAIZ_PROJETO / "dados_brutos"
PASTA_DADOS = RAIZ_PROJETO / "dados"

ALVO = "inadimplencia_proximo_mes"

ROTULOS_SEXO = {1: "masculino", 2: "feminino"}
ROTULOS_ESCOLARIDADE = {1: "pós-graduação", 2: "universidade", 3: "ensino médio", 4: "outros"}
ROTULOS_ESTADO_CIVIL = {1: "casado", 2: "solteiro", 3: "outros"}


def normalizar_nome_coluna(nome):
    """Deixa o nome em minúsculas, sem espaços, pontos ou símbolos."""
    return re.sub(r"[^a-z0-9]+", "_", str(nome).strip().lower()).strip("_")


def localizar_arquivo_bruto():
    """Procura o primeiro arquivo .csv/.xls/.xlsx dentro de dados_brutos/."""
    candidatos = sorted(
        arquivo
        for arquivo in PASTA_BRUTOS.iterdir()
        if arquivo.suffix.lower() in {".csv", ".xls", ".xlsx"}
    )
    if not candidatos:
        raise FileNotFoundError(
            f"Nenhum arquivo .csv, .xls ou .xlsx encontrado em {PASTA_BRUTOS}. "
            "Baixe a base na página da UCI e salve o arquivo nessa pasta."
        )
    return candidatos[0]


def ler_base_bruta(caminho):
    """Lê o arquivo bruto, tratando o cabeçalho de duas linhas da versão da UCI."""
    caminho = Path(caminho)
    eh_excel = caminho.suffix.lower() in {".xls", ".xlsx"}

    def ler(cabecalho):
        if eh_excel:
            return pd.read_excel(caminho, header=cabecalho)
        return pd.read_csv(caminho, header=cabecalho)

    base = ler(0)
    nomes = [normalizar_nome_coluna(coluna) for coluna in base.columns]
    # Na versão da UCI, a primeira linha traz X1, X2, ... e os nomes vêm na segunda.
    if "limit_bal" not in nomes and "x1" in nomes:
        base = ler(1)
    return base


def montar_dicionario_renomeacao():
    """Mapa dos nomes originais (normalizados) para os nomes do curso."""
    renomear = {
        "id": "id_cliente",
        "limit_bal": "limite_credito",
        "sex": "sexo",
        "education": "escolaridade",
        "marriage": "estado_civil",
        "age": "idade",
        "default_payment_next_month": ALVO,
        "y": ALVO,
    }
    # Algumas cópias da base chamam o primeiro status de pay_0, outras de pay_1.
    renomear["pay_0"] = "status_pagamento_1"
    renomear["pay_1"] = "status_pagamento_1"
    for mes in range(2, 7):
        renomear[f"pay_{mes}"] = f"status_pagamento_{mes}"
    for mes in range(1, 7):
        renomear[f"bill_amt{mes}"] = f"valor_fatura_{mes}"
        renomear[f"pay_amt{mes}"] = f"valor_pago_{mes}"
    return renomear


def padronizar_colunas(base):
    """Renomeia as colunas e confere se todas as esperadas estão presentes."""
    base = base.copy()
    base.columns = [normalizar_nome_coluna(coluna) for coluna in base.columns]
    base = base.rename(columns=montar_dicionario_renomeacao())

    esperadas = (
        ["limite_credito", "sexo", "escolaridade", "estado_civil", "idade", ALVO]
        + [f"status_pagamento_{mes}" for mes in range(1, 7)]
        + [f"valor_fatura_{mes}" for mes in range(1, 7)]
        + [f"valor_pago_{mes}" for mes in range(1, 7)]
    )
    faltantes = [coluna for coluna in esperadas if coluna not in base.columns]
    if faltantes:
        raise ValueError(f"Colunas esperadas não encontradas no arquivo: {faltantes}")

    if "id_cliente" in base.columns:
        esperadas = ["id_cliente"] + esperadas
    return base[esperadas]


def trocar_codigos_por_rotulos(serie, rotulos):
    """Troca códigos por rótulos; códigos sem documentação ficam sinalizados."""

    def converter(valor):
        if pd.isna(valor):
            return valor
        return rotulos.get(int(valor), f"código {int(valor)} (sem documentação)")

    return serie.map(converter)


def decodificar_categorias(base):
    base = base.copy()
    base["sexo"] = trocar_codigos_por_rotulos(base["sexo"], ROTULOS_SEXO)
    base["escolaridade"] = trocar_codigos_por_rotulos(base["escolaridade"], ROTULOS_ESCOLARIDADE)
    base["estado_civil"] = trocar_codigos_por_rotulos(base["estado_civil"], ROTULOS_ESTADO_CIVIL)
    return base


def separar_desenvolvimento_validacao(base, fracao_validacao, semente):
    """Sorteia a validação dentro de cada classe do alvo (estratificação)."""
    gerador = np.random.default_rng(semente)
    indices_validacao = []
    for _, grupo in base.groupby(ALVO):
        quantidade = int(round(len(grupo) * fracao_validacao))
        sorteados = gerador.choice(grupo.index.to_numpy(), size=quantidade, replace=False)
        indices_validacao.extend(sorteados.tolist())
    validacao = base.loc[sorted(indices_validacao)]
    desenvolvimento = base.drop(index=validacao.index)
    return desenvolvimento, validacao


def principal():
    analisador = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    analisador.add_argument("--entrada", type=Path, default=None, help="arquivo bruto (padrão: o primeiro em dados_brutos/)")
    analisador.add_argument("--fracao_validacao", type=float, default=0.2, help="fração reservada para validação (padrão: 0,2)")
    analisador.add_argument("--semente", type=int, default=2026, help="semente do sorteio (padrão: 2026)")
    argumentos = analisador.parse_args()

    caminho_entrada = argumentos.entrada or localizar_arquivo_bruto()
    print(f"Lendo: {caminho_entrada}")

    base = ler_base_bruta(caminho_entrada)
    base = padronizar_colunas(base)
    base = decodificar_categorias(base)
    desenvolvimento, validacao = separar_desenvolvimento_validacao(
        base, argumentos.fracao_validacao, argumentos.semente
    )

    PASTA_DADOS.mkdir(exist_ok=True)
    desenvolvimento.to_csv(PASTA_DADOS / "credito_cartoes.csv", index=False, encoding="utf-8")
    validacao.to_csv(PASTA_DADOS / "credito_cartoes_validacao.csv", index=False, encoding="utf-8")

    print(f"Base completa: {len(base)} linhas")
    print(f"Desenvolvimento: {len(desenvolvimento)} linhas | taxa do alvo: {desenvolvimento[ALVO].mean():.4f}")
    print(f"Validação: {len(validacao)} linhas | taxa do alvo: {validacao[ALVO].mean():.4f}")
    print(f"Arquivos gravados em {PASTA_DADOS}")


if __name__ == "__main__":
    principal()
