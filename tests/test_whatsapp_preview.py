import sys
import unittest

from publishers.whatsapp import WhatsAppPublisher


class StrictStdout:
    encoding = "cp1252"

    def write(self, text):
        text.encode(self.encoding, errors="strict")
        return len(text)

    def flush(self):
        pass


class WhatsAppPreviewTests(unittest.TestCase):
    def test_preview_prints_without_crashing_for_unsupported_emoji(self):
        original_stdout = sys.stdout
        sys.stdout = StrictStdout()
        try:
            WhatsAppPublisher._print_preview("🔥 OFERTA ENCONTRADA")
        finally:
            sys.stdout = original_stdout


if __name__ == "__main__":
    unittest.main()
