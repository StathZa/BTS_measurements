from utils.dependencies import re, os, pd, logging, glob, Path, load_dotenv, dotenv_values

def load_creds(ON_CONNECT: bool = os.getenv("POSIT_PRODUCT") == "CONNECT", logger: logging.Logger = None)-> dict:
    """Custom creds loader from env with environment detection capability"""
    
    if ON_CONNECT:
        logger.info(f"Running on {os.getenv('POSIT_PRODUCT')}")
        conn_info = {
                    'host': os.getenv('VERTICA_HOST'),
                    'port': int(os.getenv('VERTICA_PORT', 5433)),
                    'user': os.getenv('VERTICA_USER'),
                    'password': os.getenv('VERTICA_PASSWORD'),
                    'database': os.getenv('VERTICA_DATABASE'),
                    'tlsmode': os.getenv('VERTICA_TLSMODE', 'disable'),}
    else:
        if load_dotenv(dotenv_path=f"{Path(os.getenv('HOME'))}/dev.env",  override=True):
            conn_info = dict(dotenv_values(f"{Path(os.getenv('HOME'))}/dev.env"))
            logger.info("Loaded credentials from environment file")
        else:
            logger.warning("Failed to get credentials from environment file. Reverting to default [if exist]")
            logger.info("Available .env files:\n"+'\n'.join([f for f in os.listdir(os.getenv('HOME')) if '.env' in f]))
            load_dotenv()
            conn_info = dict(dotenv_values())

    # sanity check
    required = ['host', 'port', 'user', 'password', 'database']
    conn_info = {str(re.sub("VERTICA_", "", k)).lower(): v for k, v in conn_info.items()}

    missing = [str(re.sub(pattern="VERTICA_", repl="", string=key)) for key in required if key not in conn_info.keys()]
    if missing:
        logger.error(f"Missing env variables:\n"+'\n'.join(missing))

        conn_info['tlsmode'] = 'disable'
        logger.info("Reverting to default")
    
    return conn_info
