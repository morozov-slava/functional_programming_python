from pymonad.tools import curry


# Задание-1 
# Напишите каррированную функцию с двумя строковыми параметрами, которая вычисляет их сцепленное значение. 
# Создайте на её основе функцию, которая получает один параметр и возвращает Hello, значение - параметра.

@curry(2)
def join_strings(x: str, y: str) -> str: 
    return x + y

join_with_hello = join_strings("Hello, ")

print(join_with_hello("Ivan")) # Example



# Задание-2
# Придумайте функцию, которая получает на вход четыре аргумента: слово приветствия, знак препинания за ним, имя приветствуемого, и заключительный знак.
# Как сделать так, чтобы вариант её частичного применения получал бы в качестве единственного параметра только имя, а все остальные параметры настраивались бы другим вызовом?

@curry(4)
def greet(greeting_word: str, punctuation: str, name: str, final_sign: str) -> str:
    return greeting_word + punctuation + name + final_sign

greet_by_name = greet("Hello")(", ")
print(greet_by_name("Slava")("!"))