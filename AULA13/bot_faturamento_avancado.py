
import csv
import queue
import logging
import random
import time
import asyncio

from logging.handlers import RotatingFileHandler
from tenacity import retry, stop_after_attempt, wait_fixed


# ==========================================
# 1. CONFIGURAÇÃO DOS LOGS
# ==========================================

logger = logging.getLogger("RPA")
logger.setLevel(logging.INFO)

handler = RotatingFileHandler(
    "AULA13/app_rpa.log",
    maxBytes=1_000_000,
    backupCount=3,
    encoding="utf-8"
)

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

handler.setFormatter(formatter)
logger.addHandler(handler)


# ==========================================
# 2. CRIAÇÃO DA FILA
# ==========================================

fila_alunos = queue.Queue()


# ==========================================
# 3. PRODUTOR
# ==========================================

def produtor():
    caminho_csv = "AULA13/notas_alunos.csv"

    with open(caminho_csv, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")

        for quantidade, aluno in enumerate(leitor):
            if quantidade >= 10:
                break

            fila_alunos.put(aluno)

            logger.info(
                f"Aluno adicionado à fila: {aluno['Nome']}"
            )

    logger.info("Produtor finalizou o envio dos alunos.")


# ==========================================
# 4. LIMPEZA DOS DADOS
# ==========================================

def limpar_nota(valor):
    try:
        valor = valor.strip().replace(",", ".")

        if valor == "" or valor.upper() in ["FALTOU", "N/A"]:
            return 0.0

        return float(valor)

    except (ValueError, AttributeError):
        return 0.0


# ==========================================
# 5. LANÇAMENTO DA NOTA COM RETRY
# ==========================================

@retry(
    stop=stop_after_attempt(3),
    wait=wait_fixed(1),
    reraise=True
)
def lancar_nota_portal(nome, media_final):
    logger.info(f"Tentando lançar nota de {nome} no portal.")

    # Simulação de falha de rede
    if random.random() < 0.4:
        logger.warning(f"Falha de rede ao lançar nota de {nome}.")
        raise ConnectionError("Falha de conexão com o portal.")

    time.sleep(0.5)

    logger.info(
        f"Nota de {nome} lançada com sucesso: {media_final:.2f}"
    )

    return True


# ==========================================
# 6. CONSUMIDOR
# ==========================================

def consumidor():
    while True:
        aluno = fila_alunos.get()

        try:
            if aluno is None:
                break

            nome = aluno["Nome"].strip()

            nota01 = limpar_nota(aluno["Nota01"])
            tf01 = limpar_nota(aluno["TF01"])

            nota02 = limpar_nota(aluno["Nota02"])
            tf02 = limpar_nota(aluno["TF02"])

            # Cálculo das médias dos bimestres
            media_bimestre1 = (nota01 * 8 + tf01 * 2) / 10
            media_bimestre2 = (nota02 * 8 + tf02 * 2) / 10

            # Média final
            media_final = (
                media_bimestre1 + media_bimestre2
            ) / 2

            # Situação do aluno
            situacao = (
                "APROVADO"
                if media_final >= 6
                else "REPROVADO"
            )

            print("\n" + "=" * 40)
            print(f"Aluno: {nome}")
            print(f"Média do 1º bimestre: {media_bimestre1:.2f}")
            print(f"Média do 2º bimestre: {media_bimestre2:.2f}")
            print(f"Média final: {media_final:.2f}")
            print(f"Situação: {situacao}")
            print("=" * 40)

            logger.info(
                f"{nome} | Média final: {media_final:.2f} | {situacao}"
            )

            # Tentativa de lançamento no portal
            try:
                lancar_nota_portal(nome, media_final)

            except ConnectionError:
                logger.error(
                    f"Falha definitiva ao lançar nota de {nome} "
                    "após 3 tentativas."
                )

        finally:
            fila_alunos.task_done()


# ==========================================
# 7. EXECUÇÃO ASSÍNCRONA
# ==========================================

async def executar_robo():
    logger.info("Iniciando o robô de processamento.")

    # Executa o produtor
    produtor()

    # Cria o sinal de encerramento do consumidor
    fila_alunos.put(None)

    # Executa o consumidor sem bloquear o event loop
    await asyncio.to_thread(consumidor)

    logger.info("Processamento finalizado.")


# ==========================================
# 8. PROGRAMA PRINCIPAL
# ==========================================

if __name__ == "__main__":
    try:
        asyncio.run(executar_robo())

    except Exception:
        logger.exception("Erro inesperado na execução do robô.")

    finally:
        logger.info("Robô encerrado.")
        handler.close()
        logger.removeHandler(handler)
