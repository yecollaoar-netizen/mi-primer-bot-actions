from main import obtener_precios


def test_precios_mayores_a_cero():
    btc, eth = obtener_precios()
    assert btc > 0
    assert eth > 0
