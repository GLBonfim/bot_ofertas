import time
import random
from datetime import date, datetime

from config import (
    DAILY_OFFERS_MAX,
    DAILY_OFFERS_MIN,
    DEFAULT_STORE,
    MAX_PRODUCTS_PER_CYCLE,
    ONLY_MAX_DISCOUNT,
    POST_INTERVAL,
    PUBLISH_COOLDOWN_SECONDS,
    PRODUCTS_PER_KEYWORD,
    RUN_ONCE,
)
from services.affiliate import AffiliateService
from providers.manager import ProviderManager
from services.keywords import KeywordService
from services.formatter import Formatter
from publishers.whatsapp import WhatsAppPublisher
from services.history import HistoryService
from services.filter import ProductFilter


manager = ProviderManager()
keywords = KeywordService()
publisher = WhatsAppPublisher()
filter_service = ProductFilter()
history = HistoryService()
affiliate = AffiliateService()


class DailyOfferLimiter:
    def __init__(self, minimum, maximum, cooldown_seconds):
        self.minimum = max(1, minimum)
        self.maximum = max(self.minimum, maximum)
        self.cooldown_seconds = max(0, cooldown_seconds)
        self.current_day = None
        self.daily_target = 0
        self.posted_today = 0
        self.last_posted_at = None
        self._refresh_day_state()

    def _refresh_day_state(self):
        today = date.today()
        if self.current_day != today:
            self.current_day = today
            self.daily_target = random.randint(self.minimum, self.maximum)
            self.posted_today = 0
            self.last_posted_at = None
            print(f"Meta de hoje: {self.daily_target} ofertas.")

    def can_publish_now(self):
        self._refresh_day_state()

        if self.posted_today >= self.daily_target:
            return False, "Limite diário atingido."

        if self.last_posted_at is None:
            return True, ""

        elapsed = (datetime.now() - self.last_posted_at).total_seconds()
        if elapsed < self.cooldown_seconds:
            remaining = int(self.cooldown_seconds - elapsed)
            return False, f"Aguardando cooldown entre envios ({remaining}s restantes)."

        return True, ""

    def mark_published(self):
        self._refresh_day_state()
        self.posted_today += 1
        self.last_posted_at = datetime.now()


limiter = DailyOfferLimiter(DAILY_OFFERS_MIN, DAILY_OFFERS_MAX, PUBLISH_COOLDOWN_SECONDS)


def _matches_store(product):
    if DEFAULT_STORE in {"", "all", "todas", "todos"}:
        return True
    return product.store.strip().lower() == DEFAULT_STORE


def process_term(term):
    print(f"\nPesquisando: {term}")

    products = manager.search_products(term)
    products = [product for product in products if _matches_store(product)]

    if not products:
        print("Nenhum produto encontrado.")
        return

    ranked_products = filter_service.rank(products)
    if ONLY_MAX_DISCOUNT:
        best = filter_service.choose_best(ranked_products)
        ranked_products = [best] if best else []

    published = 0

    for product in ranked_products:
        allowed, reason = limiter.can_publish_now()
        if not allowed:
            if reason:
                print(reason)
            break

        product.url = affiliate.build(product.url, product.store)

        if history.already_posted(product.url):
            continue

        message = Formatter.create(product)

        try:
            publisher.publish(product, message)
        except Exception as error:
            print(f"Erro ao publicar no WhatsApp: {error}")
            continue

        history.save(product.url)
        limiter.mark_published()
        published += 1

        if published >= PRODUCTS_PER_KEYWORD:
            break

        time.sleep(POST_INTERVAL)

    if published == 0:
        print("Nenhuma oferta nova e válida para publicar.")

    return published


def run_once():
    allowed, reason = limiter.can_publish_now()
    if not allowed and reason == "Limite diário atingido.":
        print("Limite diário já atingido. Aguardando próximo dia.")
        return

    seed_keywords = keywords.load()
    terms = manager.get_search_terms(seed_keywords)

    if not terms:
        print("Sem termos de busca disponíveis.")
        return

    total_published = 0

    for term in terms:
        total_published += process_term(term)
        if total_published >= MAX_PRODUCTS_PER_CYCLE:
            print(f"Limite do ciclo atingido: {MAX_PRODUCTS_PER_CYCLE} ofertas publicadas.")
            break

        time.sleep(POST_INTERVAL)


def run():
    while True:
        run_once()
        time.sleep(POST_INTERVAL)


if __name__ == "__main__":
    if RUN_ONCE:
        run_once()
    else:
        run()