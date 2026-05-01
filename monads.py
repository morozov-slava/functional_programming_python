from pymonad.maybe import Just, Nothing


# Задача: В статье есть вторая задача про канатоходца, тоже по сути в декларативном стиле. Перепишите её на работу с PyMonad.
# Обратите внимание, что, во-первых, поле .result (извлечение данных из функтора) в оригинальном примере надо заменить на метод getValue() 
# (в последней версии PyMonad он вроде был заменён на прямой доступ к полю value, как раньше был result), и во-вторых, в функции вывода результата
# show() случай, когда канатоходец упал, выявляется простой проверкой параметра maybe на равенство Nothing. Если канатоходец держится нормально,
# то результат будет представлен в виде функтора Just(), который обёртывает список из двух элементов (сколько птиц слева и сколько птиц справа). 


def to_left(num):
    def inner(pair):
        l, r = pair
        if abs((l + num) - r) > 4:
            return Nothing
        return Just((l + num, r))
    return inner


def to_right(num):
    def inner(pair):
        l, r = pair
        if abs((r + num) - l) > 4:
            return Nothing
        return Just((l, r + num))
    return inner


def banana(x):
    return Nothing


def show(maybe):
    if maybe == Nothing:
        print("упал")
    else:
        print("не упал", maybe.value)

# начальное состояние
begin = Just((0, 0))

show(begin.bind(to_left(2)).bind(to_right(5)).bind(to_left(-2)))  
show(begin.bind(to_left(2)).bind(to_right(5)).bind(to_left(-1)))
show(begin.bind(to_left(2)).bind(banana).bind(to_right(5)).bind(to_left(-1)))