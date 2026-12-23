import sys

import uvicorn

from src.main import app
from src.shared.config import HOST, PORT
from src.shared.db import DB_PATH


def main() -> None:
    print(f"Banco:  {DB_PATH}")
    print(f"Docs:   http://{HOST}:{PORT}/docs")
    if HOST == "0.0.0.0":
        print("AVISO: exposto na rede. Firewall e escopo de acesso são sua responsabilidade.")
    # SSE mantém conexão aberta esperando push do servidor - sem teto, o
    # shutdown gracioso do uvicorn espera essas conexões fecharem pra sempre.
    # No Windows, o Proactor fecha o socket de escuta quando um accept falha (WinError 64).
    loop = "asyncio:SelectorEventLoop" if sys.platform == "win32" else "auto"
    uvicorn.run(
        app, host=HOST, port=PORT, log_level="info", timeout_graceful_shutdown=5, loop=loop
    )


if __name__ == "__main__":
    main()
