import re

import pywhatkit

from config import (
    WHATSAPP_TO,
    WHATSAPP_WEB_CLOSE_TAB,
    WHATSAPP_WEB_CLOSE_TIME,
    WHATSAPP_WEB_WAIT_TIME,
)


class WhatsAppWebPublisher:
    def __init__(self):
        self.to = WHATSAPP_TO
        self.wait_time = WHATSAPP_WEB_WAIT_TIME
        self.close_tab = WHATSAPP_WEB_CLOSE_TAB
        self.close_time = WHATSAPP_WEB_CLOSE_TIME

    def publish(self, product, message):
        phone = self._normalize_phone(self.to)
        if not phone:
            raise RuntimeError("WHATSAPP_TO não configurado para envio via WhatsApp Web.")

        pywhatkit.sendwhatmsg_instantly(
            phone_no=phone,
            message=message,
            wait_time=self.wait_time,
            tab_close=self.close_tab,
            close_time=self.close_time,
        )
        return True

    @staticmethod
    def _normalize_phone(raw):
        digits = re.sub(r"\D", "", raw or "")
        if not digits:
            return ""
        return f"+{digits}"
