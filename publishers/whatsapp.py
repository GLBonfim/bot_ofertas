import sys

from config import (
    POST_ENABLED,
    WHATSAPP_BACKUP_CHANNEL,
    WHATSAPP_CHANNEL,
)
from publishers.whatsapp_meta import WhatsAppMetaPublisher
from publishers.whatsapp_web import WhatsAppWebPublisher


class WhatsAppPublisher:
    def __init__(self):
        self.enabled = POST_ENABLED
        self.channel = WHATSAPP_CHANNEL
        self.backup_channel = WHATSAPP_BACKUP_CHANNEL
        self.publishers = {
            "web": WhatsAppWebPublisher(),
            "meta": WhatsAppMetaPublisher(),
        }

    def publish(self, product, message):
        if not self.enabled:
            self._print_preview(message)
            return True

        primary = self.publishers.get(self.channel)
        if primary is None:
            print(f"[WARN] Canal '{self.channel}' inválido. Usando modo preview.")
            self._print_preview(message)
            return False

        try:
            return primary.publish(product, message)
        except Exception as primary_error:
            print(f"[WARN] Falha no canal principal ({self.channel}): {primary_error}")

            backup = self.publishers.get(self.backup_channel)
            if backup and backup is not primary:
                try:
                    print(f"[INFO] Tentando canal backup: {self.backup_channel}")
                    return backup.publish(product, message)
                except Exception as backup_error:
                    print(f"[WARN] Falha no backup ({self.backup_channel}): {backup_error}")

            self._print_preview(message)
            return False

    @staticmethod
    def _print_preview(message):
        safe_message = WhatsAppPublisher._safe_console_message(message)
        print("=" * 60)
        print(safe_message)
        print("=" * 60)

    @staticmethod
    def _safe_console_message(message):
        if not message:
            return ""

        try:
            if hasattr(sys.stdout, "encoding") and sys.stdout.encoding:
                message.encode(sys.stdout.encoding)
            return message
        except UnicodeEncodeError:
            fallback = message.encode("ascii", errors="ignore").decode("ascii")
            return fallback or "[mensagem sem caracteres suportados]"