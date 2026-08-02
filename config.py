import json
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def _as_bool(value, default=False):
	if value is None:
		return default
	return str(value).strip().lower() in {"1", "true", "yes", "on"}


def _load_settings():
	settings_path = Path("settings.json")
	if not settings_path.exists():
		return {}

	try:
		return json.loads(settings_path.read_text(encoding="utf-8"))
	except (json.JSONDecodeError, OSError):
		return {}


_settings = _load_settings()

POST_INTERVAL = int(os.getenv("POST_INTERVAL", str(_settings.get("interval", 900))))
DAILY_OFFERS_MIN = int(os.getenv("DAILY_OFFERS_MIN", str(_settings.get("daily_offers_min", 5))))
DAILY_OFFERS_MAX = int(os.getenv("DAILY_OFFERS_MAX", str(_settings.get("daily_offers_max", 6))))
PUBLISH_COOLDOWN_SECONDS = int(
	os.getenv("PUBLISH_COOLDOWN_SECONDS", str(_settings.get("publish_cooldown_seconds", 14400)))
)
PRODUCTS_PER_KEYWORD = int(
	os.getenv("PRODUCTS_PER_KEYWORD", str(_settings.get("products_per_keyword", 1)))
)
MAX_PRODUCTS_PER_CYCLE = int(
	os.getenv("MAX_PRODUCTS_PER_CYCLE", str(_settings.get("max_products_per_cycle", 8)))
)
MIN_DISCOUNT = int(os.getenv("MIN_DISCOUNT", str(_settings.get("min_discount", 15))))
MAX_PRICE = float(os.getenv("MAX_PRICE", str(_settings.get("max_price", 1200))))
MIN_SOLD_COUNT = int(os.getenv("MIN_SOLD_COUNT", str(_settings.get("min_sold_count", 250))))
ONLY_MAX_DISCOUNT = _as_bool(
	os.getenv("ONLY_MAX_DISCOUNT", str(_settings.get("max_discount", False))),
	default=False,
)
TREND_DISCOVERY_ENABLED = _as_bool(
	os.getenv("TREND_DISCOVERY_ENABLED", str(_settings.get("trend_discovery_enabled", True))),
	default=True,
)
TREND_TERMS_LIMIT = int(
	os.getenv("TREND_TERMS_LIMIT", str(_settings.get("trend_terms_limit", 20)))
)

ENABLE_MERCADO_LIVRE = _as_bool(os.getenv("ENABLE_MERCADO_LIVRE", "true"), default=True)
ENABLE_FAKE_PROVIDER = _as_bool(os.getenv("ENABLE_FAKE_PROVIDER", "false"), default=False)

DEFAULT_STORE = os.getenv("STORE", str(_settings.get("store", "all"))).strip().lower()
POST_ENABLED = _as_bool(os.getenv("POST_ENABLED", str(_settings.get("post_enabled", True))), default=True)
WHATSAPP_CHANNEL = os.getenv("WHATSAPP_CHANNEL", "web").strip().lower()
WHATSAPP_BACKUP_CHANNEL = os.getenv("WHATSAPP_BACKUP_CHANNEL", "meta").strip().lower()

WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN", "").strip()
WHATSAPP_PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID", "").strip()
WHATSAPP_TO = os.getenv("WHATSAPP_TO", "").strip()
WHATSAPP_API_VERSION = os.getenv("WHATSAPP_API_VERSION", "v21.0")
WHATSAPP_SEND_IMAGE_FIRST = _as_bool(os.getenv("WHATSAPP_SEND_IMAGE_FIRST", "true"), default=True)
WHATSAPP_WEB_WAIT_TIME = int(os.getenv("WHATSAPP_WEB_WAIT_TIME", "15"))
WHATSAPP_WEB_CLOSE_TAB = _as_bool(os.getenv("WHATSAPP_WEB_CLOSE_TAB", "true"), default=True)
WHATSAPP_WEB_CLOSE_TIME = int(os.getenv("WHATSAPP_WEB_CLOSE_TIME", "3"))

AFFILIATE_DEFAULT_SUFFIX = os.getenv("AFFILIATE_DEFAULT_SUFFIX", "")
AFFILIATE_TEMPLATE_AMAZON = os.getenv("AFFILIATE_TEMPLATE_AMAZON", "")
AFFILIATE_TEMPLATE_SHOPEE = os.getenv("AFFILIATE_TEMPLATE_SHOPEE", "")
AFFILIATE_TEMPLATE_MERCADO_LIVRE = os.getenv("AFFILIATE_TEMPLATE_MERCADO_LIVRE", "")

RUN_ONCE = _as_bool(os.getenv("RUN_ONCE", "false"), default=False)