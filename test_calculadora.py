
from calculadora import Calculadora
import pytest

calc = Calculadora()

def test_soma():
    assert calc.soma(10, 5) == 15
    assert isinstance(calc.soma(10, 5), (int, float))

def test_subtracao():
    assert calc.subtracao(10, 5) == 5
    assert isinstance(calc.subtracao(10, 5), (int, float))

def test_multiplicacao():
    assert calc.multiplicacao(3, 4) == 12
    assert isinstance(calc.multiplicacao(3, 4), (int, float))

def test_divisao():
    assert calc.divisao(10, 2) == 5
    assert isinstance(calc.divisao(10, 2), (int, float))

def test_divisao_por_zero():
    with pytest.raises(ZeroDivisionError):
        calc.divisao(10, 0)

def test_potenciacao():
    assert calc.potenciacao(2, 3) == 8
    assert isinstance(calc.potenciacao(2, 3), (int, float))

def test_raiz_quadrada():
    assert calc.raiz_quadrada(16) == 4
    assert isinstance(calc.raiz_quadrada(16), (int, float))

def test_raiz_quadrada_negativo():
    with pytest.raises(ValueError):
        calc.raiz_quadrada(-9)

def test_media_lista_pequena():
    assert calc.media([10, 20]) == 15
    assert isinstance(calc.media([10, 20]), (int, float))

def test_media_lista_grande():
    assert calc.media([1, 2, 3, 4, 5]) == 3
    assert isinstance(calc.media([1, 2, 3, 4, 5]), (int, float))

def test_media_lista_vazia():
    with pytest.raises(ValueError):
        calc.media([])

        
    
