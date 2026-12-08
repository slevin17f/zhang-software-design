def sell_single(product, quantity, stock):
    if quantity <= 0:
        raise ValueError('quantity')
    required = {product['sku']: quantity}
    if any(stock.get(sku, 0) < count for sku, count in required.items()):
        raise ValueError('stock')
    for sku, count in required.items():
        stock[sku] -= count
    return {'total_cents': product['price_cents'] * quantity, 'consumed': required}


def sell_bundle(product, quantity, stock):
    if quantity <= 0:
        raise ValueError('quantity')
    required = {}
    for sku, count in product['components']:
        required[sku] = required.get(sku, 0) + count * quantity
    if any(stock.get(sku, 0) < count for sku, count in required.items()):
        raise ValueError('stock')
    for sku, count in required.items():
        stock[sku] -= count
    return {'total_cents': product['price_cents'] * quantity, 'consumed': required}
