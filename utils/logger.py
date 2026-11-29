import logging
import pathlib
from datetime import datetime

RAIZ = pathlib.Path(__file__).resolve().parent.parent
logs_dir = RAIZ / "logs"
logs_dir.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%d%m%Y_%H%M%S")

logging.basicConfig(
    filename=logs_dir / f"log_{timestamp}.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    encoding="utf-8",
    force=True,
)

logger = logging.getLogger("talento_tech")
