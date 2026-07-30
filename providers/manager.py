from config import ENABLE_FAKE_PROVIDER, ENABLE_MERCADO_LIVRE, TREND_DISCOVERY_ENABLED, TREND_TERMS_LIMIT

from .fake import FakeProvider
from .mercadolivre import MercadoLivreProvider


class ProviderManager:

    def __init__(self):
        self.providers = []
        self.fallback_provider = FakeProvider()

        if ENABLE_MERCADO_LIVRE:
            self.providers.append(MercadoLivreProvider())

        if ENABLE_FAKE_PROVIDER or not self.providers:
            self.providers.append(self.fallback_provider)

    def search_products(self, keyword):

        products = []

        for provider in self.providers:

            try:

                products.extend(provider.search(keyword))

            except Exception as e:

                print(e)

        if not products and self.fallback_provider not in self.providers:
            print("Usando fallback local de ofertas para manter o bot ativo.")
            products.extend(self.fallback_provider.search(keyword))

        return products

    def get_search_terms(self, seed_keywords):
        terms = [keyword.strip() for keyword in seed_keywords if keyword and keyword.strip()]

        if TREND_DISCOVERY_ENABLED:
            for provider in self.providers:
                try:
                    terms.extend(provider.get_trending_terms(limit=TREND_TERMS_LIMIT))
                except Exception as error:
                    print(f"Falha ao carregar tendências: {error}")

        deduped = []
        seen = set()

        for term in terms:
            normalized = term.casefold()
            if normalized in seen:
                continue
            seen.add(normalized)
            deduped.append(term)

        return deduped