import io
import os
import logging
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from ftplib import FTP, all_errors
from dotenv import load_dotenv

# ----------------------------------------------------------------------
# 1. Configuração de Logs
# ----------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("sitemap_updater.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

# ----------------------------------------------------------------------
# 2. Carregar e Validar Variáveis de Ambiente
# ----------------------------------------------------------------------
load_dotenv()

FTP_HOST = os.getenv("FTP_HOST")
FTP_PORT = int(os.getenv("FTP_PORT", 21))
FTP_USER = os.getenv("FTP_USER")
FTP_PASS = os.getenv("FTP_PASS")
FTP_REMOTE_PATH = os.getenv("FTP_REMOTE_PATH", "/public_html/sitemap.xml")

if not all([FTP_HOST, FTP_USER, FTP_PASS]):
    logging.critical("Erro: Variáveis FTP_HOST, FTP_USER ou FTP_PASS não foram definidas no arquivo .env.")
    raise SystemExit(1)

# ----------------------------------------------------------------------
# 3. Lógica Principal de Atualização
# ----------------------------------------------------------------------
def update_sitemap():
    logging.info("Iniciando processo de atualização do sitemap.xml...")
    ftp = FTP()

    try:
        # Conexão com o servidor FTP
        logging.info(f"Conectando ao servidor FTP {FTP_HOST}:{FTP_PORT}...")
        ftp.connect(host=FTP_HOST, port=FTP_PORT, timeout=30)
        ftp.login(user=FTP_USER, passwd=FTP_PASS)
        logging.info("Autenticação FTP realizada com sucesso.")

        # Download do arquivo XML da HostGator para a memória RAM
        xml_buffer = io.BytesIO()
        logging.info(f"Baixando o arquivo remoto: {FTP_REMOTE_PATH}...")
        ftp.retrbinary(f"RETR {FTP_REMOTE_PATH}", xml_buffer.write)
        xml_buffer.seek(0)

        # Registra os namespaces para preservar a sintaxe original do XML
        namespaces = {
            '': 'http://www.sitemaps.org/schemas/sitemap/0.9',
            'xhtml': 'http://www.w3.org/1999/xhtml'
        }
        for prefix, uri in namespaces.items():
            ET.register_namespace(prefix, uri)

        # Parsing do conteúdo XML
        tree = ET.parse(xml_buffer)
        root = tree.getroot()

        # Gerar a data atual no formato ISO 8601 UTC (ex: 2026-07-21T14:30:00+00:00)
        now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
        
        updated_urls = 0
        ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

        # Atualização da tag <lastmod> em todas as URLs presentes
        for url_element in root.findall('sm:url', ns):
            lastmod_elem = url_element.find('sm:lastmod', ns)
            if lastmod_elem is not None:
                lastmod_elem.text = now_utc
                updated_urls += 1

        if updated_urls == 0:
            logging.warning("Nenhuma tag <lastmod> foi encontrada para atualização no XML.")
            return

        # Preparar o arquivo XML modificado em memória para o envio
        output_buffer = io.BytesIO()
        tree.write(output_buffer, encoding='utf-8', xml_declaration=True)
        output_buffer.seek(0)

        # Envio (Upload) do XML atualizado para a HostGator
        logging.info("Enviando o sitemap.xml atualizado de volta ao servidor...")
        ftp.storbinary(f"STOR {FTP_REMOTE_PATH}", output_buffer)
        
        logging.info(f"Sucesso! {updated_urls} URL(s) atualizada(s) para a data {now_utc}.")

    except all_errors as ftp_err:
        logging.error(f"Erro de comunicação/operação no FTP: {ftp_err}")
    except ET.ParseError as xml_err:
        logging.error(f"Erro ao processar o arquivo XML baixado: {xml_err}")
    except Exception as e:
        logging.error(f"Ocorreu um erro inesperado: {e}")
    finally:
        try:
            ftp.quit()
            logging.info("Conexão FTP encerrada com segurança.")
        except Exception:
            ftp.close()

if __name__ == "__main__":
    update_sitemap()