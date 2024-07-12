# Written with love from dru1d
# Think it. Dream it. Do it.

import logging
import requests

from outflank_stage1.bot import BaseBot
from outflank_stage1.implant import Implant

class SlackNotification(BaseBot):
    SLACK_WEBHOOK_URL = "<INSERT_SLACK_WEBHOOK>"

    def __init__(self):
        super().__init__()
        self._logger = logging.getLogger(__name__)
        logging.basicConfig(level=logging.INFO)

    def on_new_implant(self, implant: Implant):
        self._logger.info(f"on_new_implant: Received new implant with UID {implant.get_uid()}.")

        arch_mapping = {
            'ImplantArch.INTEL_X64': 'x64',
            'ImplantArch.INTEL_X86': 'x86'
        }
        arch = str(implant.get_arch())
        arch_str = arch_mapping.get(arch, 'unknown')  # Default to 'unknown' if not found

        message = {
            "username": implant.get_username(),
            "hostname": implant.get_hostname(),
            "os": implant.get_os(),
            "arch": arch_str,
            "first_seen": implant.get_first_seen().isoformat(),
            "pid": implant.get_pid(),
            "proc_name": implant.get_proc_name()
        }

        try:
            response = requests.post(SlackNotification.SLACK_WEBHOOK_URL, json=message)
            response.raise_for_status()
            self._logger.info("Notification sent successfully.")
        except requests.exceptions.HTTPError as err:
            self._logger.error(f"HTTP error occurred: {err}")
        except Exception as err:
            self._logger.error(f"An error occurred: {err}")
