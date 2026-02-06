import os
from pathlib import Path
from dotenv import load_dotenv

from mods.sql_server import connect_sql_server, run_query
from mods.excel import save_dataframe_to_excel
from mods.mailer import send_email
from mods.logger import get_logger

def main():
    logger = get_logger("INADIMPLENTES_EXTERNOS")
    load_dotenv()

    try:
        base_dir = Path(__file__).resolve().parent

        sql_path = base_dir / "sql" / "inadimplentes_externos.sql"
        output_excel = base_dir / "tests" / "MAILING_INADIMPLENTES.xlsx"

        logger.info("Carregando variáveis de ambiente")

        db_conn_str = os.getenv("DB_CRM_CONN_STR")

        email_user = os.getenv("EMAIL_USER")
        email_pass = os.getenv("EMAIL_PASS")
        email_host = os.getenv("EMAIL_HOST")
        email_port = int(os.getenv("EMAIL_PORT"))
        email_to = os.getenv("EMAIL_TO").split(",")

        logger.info("Conectando ao SQL Server")
        conn = connect_sql_server(db_conn_str)

        logger.info("Lendo SQL")
        query = sql_path.read_text(encoding="utf-8")

        logger.info("Executando query")
        df = run_query(conn, query)

        if df.empty:
            logger.warning("Query retornou zero registros")

        logger.info("Calculando métricas")
        clientes_unicos = df["CPF"].nunique()
        valor_potencial = df["VALOR_TITULO"].sum()

        logger.info("Salvando Excel")
        save_dataframe_to_excel(df, output_excel)

        body = f"""
Olá,

Segue em anexo o mailing de inadimplentes externos.

Clientes únicos: {clientes_unicos}
Valor potencial: R$ {valor_potencial:,.2f}

Arquivo gerado automaticamente pelo Jenkins.

Atenciosamente,
ASBEVI Tecnologia
"""

        logger.info("Enviando e-mail")
        send_email(
            subject="Mailing – Inadimplentes Externos",
            body=body,
            attachment_path=output_excel,
            email_user=email_user,
            email_pass=email_pass,
            email_host=email_host,
            email_port=email_port,
            email_to=email_to
        )

        logger.info("Processo finalizado com sucesso")

    except Exception as e:
        logger.exception("Erro fatal no processo")
        raise e

if __name__ == "__main__":
    main()
