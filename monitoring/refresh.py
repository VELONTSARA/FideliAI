
import logging
import subprocess
import sys
import threading
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

logger = logging.getLogger(__name__)

refresh_lock = threading.Lock()


def refresh_monitoring():
    logger.warning("=== REFRESH MONITORING DÉCLENCHÉ ===")

    scripts = [
        "monitoring.data_drift",
        "monitoring.prediction_drift"
    ]

    with refresh_lock:
        for script in scripts:
            try:
                logger.warning("Exécution de %s", script)

                subprocess.run(
                    [sys.executable, "-m", script],
                    cwd=BASE_DIR,
                    check=True
                )

                logger.warning("%s terminé avec succès", script)

            except subprocess.CalledProcessError:
                logger.exception("Échec de %s", script)

    logger.warning("=== REFRESH MONITORING TERMINÉ ===")
