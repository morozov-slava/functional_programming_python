# Задача: генерация уникальных ID (счётчик). Созданием объектов с уникальных идентификатором

from pymonad.tools import curry
from pymonad.state import State


@curry(1)
def create_user(name):
    def computation(state):
        new_id = state
        user = {"id": new_id, "name": name}
        return user, state + 1
    return State(computation)


@curry(2)
def create_order(amount, user):
    def computation(state):
        new_id = state
        order = {
            "id": new_id,
            "user_id": user["id"],
            "amount": amount
        }
        return (user, order), state + 1
    return State(computation)


program = (
    create_user("Martin")
    .then(lambda user1: create_order(100, user1))
    .then(lambda user2: create_user("Lola"))
    .then(lambda user3: create_order(250, user3))
)
result = program.run(1)
print(result)