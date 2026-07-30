class Formatter:

    @staticmethod
    def create(product):
        return (
            f"🔥 OFERTA ENCONTRADA\n\n"
            f"🛍 Produto: {product.title}\n"
            f"🏪 Loja: {product.store}\n"
            f"💰 Preço normal: R$ {product.old_price:.2f}\n"
            f"⚡ Preço promocional: R$ {product.price:.2f}\n"
            f"✅ Desconto: {product.discount}% OFF\n\n"
            f"👥 Compras estimadas: {product.sold_count}\n\n"
            f"🔗 Link com afiliado:\n{product.url}"
        )