from urllib.parse import parse_qsl, quote_plus, urlencode, urlparse, urlunparse

from config import (
    AFFILIATE_DEFAULT_SUFFIX,
    AFFILIATE_TEMPLATE_AMAZON,
    AFFILIATE_TEMPLATE_MERCADO_LIVRE,
    AFFILIATE_TEMPLATE_SHOPEE,
)


class AffiliateService:
    def __init__(self):
        self.templates = {
            "amazon": AFFILIATE_TEMPLATE_AMAZON,
            "shopee": AFFILIATE_TEMPLATE_SHOPEE,
            "mercado livre": AFFILIATE_TEMPLATE_MERCADO_LIVRE,
            "mercadolivre": AFFILIATE_TEMPLATE_MERCADO_LIVRE,
        }

    def build(self, url, store):
        if not url:
            return url

        template = self.templates.get(store.strip().lower(), "") if store else ""
        if template:
            encoded_url = quote_plus(url)
            return template.format(url=url, encoded_url=encoded_url)

        if AFFILIATE_DEFAULT_SUFFIX:
            return self._append_query(url, AFFILIATE_DEFAULT_SUFFIX)

        return url

    @staticmethod
    def _append_query(url, suffix):
        parsed = urlparse(url)
        query = dict(parse_qsl(parsed.query, keep_blank_values=True))
        query.update(dict(parse_qsl(suffix, keep_blank_values=True)))

        return urlunparse(
            (
                parsed.scheme,
                parsed.netloc,
                parsed.path,
                parsed.params,
                urlencode(query),
                parsed.fragment,
            )
        )
