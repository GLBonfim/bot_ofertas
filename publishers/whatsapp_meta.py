import requests

from config import (
    WHATSAPP_API_VERSION,
    WHATSAPP_PHONE_NUMBER_ID,
    WHATSAPP_SEND_IMAGE_FIRST,
    WHATSAPP_TO,
    WHATSAPP_TOKEN,
)


class WhatsAppMetaPublisher:
    def __init__(self):
        self.token = WHATSAPP_TOKEN
        self.phone_number_id = WHATSAPP_PHONE_NUMBER_ID
        self.to = WHATSAPP_TO
        self.send_image_first = WHATSAPP_SEND_IMAGE_FIRST
        self.api_url = (
            f"https://graph.facebook.com/{WHATSAPP_API_VERSION}/{self.phone_number_id}/messages"
            if self.phone_number_id
            else ""
        )

    def publish(self, product, message):
        if not self._ready_for_api():
            raise RuntimeError("Credenciais da Meta ausentes para envio oficial.")

        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

        if self.send_image_first and product.image:
            image_payload = {
                "messaging_product": "whatsapp",
                "to": self.to,
                "type": "image",
                "image": {"link": product.image},
            }
            self._post(headers, image_payload)

        text_payload = {
            "messaging_product": "whatsapp",
            "to": self.to,
            "type": "text",
            "text": {
                "preview_url": True,
                "body": message,
            },
        }
        self._post(headers, text_payload)
        return True

    def _post(self, headers, payload):
        response = requests.post(self.api_url, headers=headers, json=payload, timeout=20)
        response.raise_for_status()

    def _ready_for_api(self):
        return all([self.token, self.phone_number_id, self.to, self.api_url])
