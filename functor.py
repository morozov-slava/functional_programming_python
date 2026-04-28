from pymonad.tools import curry
from pymonad.maybe import Just
from pymonad.list import ListMonad


@curry(2)
def add(x, y):
    return x + y


# Задание: На основе функции add() сделайте функцию add10() с одним Just-аргументом, которая прибавляет 10 к Just- или List-аргументу.
add10 = lambda val: val.map(lambda x: x + 10)


# Examples
print(add10(Just(5)))             # Just 15
print(add10(Just(-3)))            # Just 7
print(add10(ListMonad(1, 2, 3)))  # [11, 12, 13]
  
