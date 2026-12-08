def _single_requirements(product, quantity):
    return {product['sku']: quantity}


def _bundle_requirements(product, quantity):
    required = {}
    for sku, count in product['components']:
        required[sku] = required.get(sku, 0) + count * quantity
    return required


def _sell(product, quantity, stock, requirements):
    """Execute a sale with the product's inventory requirement rule."""
    if quantity <= 0:
        raise ValueError('quantity')
    required = requirements(product, quantity)
    if any(stock.get(sku, 0) < count for sku, count in required.items()):
        raise ValueError('stock')
    for sku, count in required.items():
        stock[sku] -= count
    return {'total_cents': product['price_cents'] * quantity, 'consumed': required}


def sell_single(product, quantity, stock):
    return _sell(product, quantity, stock, _single_requirements)


def sell_bundle(product, quantity, stock):
    return _sell(product, quantity, stock, _bundle_requirements)
