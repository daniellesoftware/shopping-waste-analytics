import csv
import hashlib
from collections import defaultdict
from datetime import datetime

def gerar_hash_integridade(conteudo_texto):
    """Gera uma assinatura SHA-256 para garantir que o relatorio nao foi adulterado."""
    return hashlib.sha256(conteudo_texto.encode("utf-8")).hexdigest()

def analisar_residuos(arquivo_csv):
    peso_total = 0.0
    peso_correto = 0.0
    peso_erro_segregacao = 0.0
    custo_total = 0.0
    custo_desperdicio_erro = 0.0

    total_registros = 0
    ocorrencias_erro = 0

    peso_por_tipo = defaultdict(float)
    erros_por_setor = defaultdict(int)
    peso_por_setor = defaultdict(float)

    try:
        with open(arquivo_csv, mode="r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                total_registros += 1
                setor = linha["setor"]
                tipo = linha["tipo_residuo"]
                peso = float(linha["peso_kg"])
                correta = linha["segregacao_correta"].strip().lower()
                custo = float(linha["custo_destinacao_r$"])

                peso_total += peso
                custo_total += custo
                peso_por_tipo[tipo] += peso
                peso_por_setor[setor] += peso

                if correta == "sim":
                    peso_correto += peso
                else:
                    peso_erro_segregacao += peso
                    custo_desperdicio_erro += custo
                    ocorrencias_erro += 1
                    erros_por_setor[setor] += 1

    except FileNotFoundError:
        print(f"Erro: O arquivo '{arquivo_csv}' nao foi encontrado.")
        return

    if total_registros == 0:
        print("Nenhum registro encontrado na planilha.")
        return

    taxa_segregacao_correta = (peso_correto / peso_total) * 100
    taxa_erro = (ocorrencias_erro / total_registros) * 100

    data_geracao = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    linhas_relatorio = [
        "=" * 60,
        "RELATORIO MENSAL DE SUSTENTABILIDADE E RASTREABILIDADE (ESG)",
        "Projeto: Sistema de Gestao de Residuos para Shopping Center",
        f"Data de emissao: {data_geracao}",
        "=" * 60,
        f"Total de coletas analisadas: {total_registros}",
        f"Volume Total Pesado: {peso_total:.2f} kg",
        f"Volume Segregado Corretamente: {peso_correto:.2f} kg ({taxa_segregacao_correta:.1f}%)",
        f"Volume com Erro/Contaminacao: {peso_erro_segregacao:.2f} kg",
        f"Taxa de Ocorrencia de Erros: {taxa_erro:.1f}% ({ocorrencias_erro} falhas)",
        "-" * 60,
        f"Custo Total de Destinacao: R$ {custo_total:.2f}",
        f"Custo Extra por Erro de Segregacao: R$ {custo_desperdicio_erro:.2f}",
        "-" * 60,
        "VOLUME POR TIPO DE RESIDUO (ODS 11, 12 e 13):",
    ]

    for tipo, kg in peso_por_tipo.items():
        percentual = (kg / peso_total) * 100
        linhas_relatorio.append(f"  - {tipo}: {kg:.2f} kg ({percentual:.1f}%)")

    linhas_relatorio.append("-" * 60)
    linhas_relatorio.append("ALERTA DE SETORES COM ERRO DE DESCARTE (Foco Educacao Ambiental):")

    if erros_por_setor:
        for setor, qtd_erros in sorted(erros_por_setor.items(), key=lambda x: x[1], reverse=True):
            linhas_relatorio.append(f"  [!] {setor}: {qtd_erros} ocorrencia(s) de mistura")
    else:
        linhas_relatorio.append("  Nenhum erro de segregacao registrado no periodo.")

    corpo_relatorio = "\n".join(linhas_relatorio)
    assinatura_sha256 = gerar_hash_integridade(corpo_relatorio)

    relatorio_final = (
        f"{corpo_relatorio}\n"
        f"{'=' * 60}\n"
        f"RASTREABILIDADE DIGITAL (Hash SHA-256):\n{assinatura_sha256}\n"
        f"{'=' * 60}\n"
    )

    print(relatorio_final)

    with open("relatorio_sustentabilidade.txt", mode="w", encoding="utf-8") as saida:
        saida.write(relatorio_final)

    print("Arquivo 'relatorio_sustentabilidade.txt' gerado com sucesso!")

if __name__ == "__main__":
    analisar_residuos("pesagem_residuos.csv")
