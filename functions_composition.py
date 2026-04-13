from pymonad.tools import curry


# 3.1. Напишите функцию частичного применения tag(), которая получает на вход два строковых параметра: название HTML-тега, и значение. 
# Эта функция оборачивает значение тегом с учётом открывающего и закрывающего тега, например:
# tag('b', 'string') # <b>string</b>
# На основе tag подготовьте две функции bold и italic, которые оборачивают значение в теги b и i.

@curry(2)
def tag(html_tag: str, value: str) -> str:
    return "<" + html_tag + ">" + value + "</" + html_tag + ">"

bold = tag("b")
italic = tag("i")



# 3.2. Расширьте функцию tag третьим параметром attr (тип словарь), который добавляет к тегу набор свойств (их может быть несколько).
# Например: `tag('li', {'class': 'list-group'}, 'item 23')`
# Результатом будет <li class="list-group">item 23</li>

@curry(3)
def tag(tag_name: str, attr: dict, value: str) -> str:
    attrs = " " + " ".join(f'{k}="{v}"' for k, v in attr.items())
    return f"<{tag_name}{attrs}>{value}</{tag_name}>" 
