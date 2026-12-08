import copy
import importlib.util
import random
from pathlib import Path

root = Path(__file__).parent

def load(name):
    spec = importlib.util.spec_from_file_location(name, root / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def observe(module, name, product, quantity, stock):
    product = copy.deepcopy(product)
    stock = copy.deepcopy(stock)
    try:
        outcome = ('return', getattr(module, name)(product, quantity, stock))
    except Exception as error:
        outcome = ('raise', type(error).__name__, str(error))
    return outcome, product, stock

original = load('original')
solution = load('solution')
rng = random.Random(42)
count = 0
for _ in range(200):
    stock = {sku: rng.randrange(10) for sku in ['A', 'B']}
    quantity = rng.randrange(-1, 5)
    price = rng.randrange(10000)
    single = {'sku': rng.choice(['A', 'B', 'C']), 'price_cents': price}
    bundle = {'components': [(rng.choice(['A', 'B', 'C']), rng.randrange(1, 4)) for _ in range(rng.randrange(5))], 'price_cents': price}
    for name, product in [('sell_single', single), ('sell_bundle', bundle)]:
        expected = observe(original, name, product, quantity, stock)
        actual = observe(solution, name, product, quantity, stock)
        assert actual == expected, (name, product, quantity, stock, expected, actual)
        count += 1
print(f'{count}/{count} differential cases passed, including result, exception and input state')
