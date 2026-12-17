#  ============================== collections ===================================


fruits = ['apple', 'orange', 'banana', 'mango']  # list
colors = ['red', 'green', 'blue']  # tuple (кортеж(
student = {"name": "veta", "age": 17, "price": 18.65, "is_name": True}  # dict
score = {2, 8, 0, 3, 7, 3, 2}  # set

# ======================list(список) ===============================

nummbers = [1, 2, 3, 4, 5]

mix = ["str", 78, True, 78.90]

empty_list = []
print(nummbers)
print(mix)
print(empty_list)
print(len(nummbers))
print(nummbers[4])
print(nummbers[::-1])
print(nummbers[-1])

mix.append("str2")
print(mix)

mix[2] = False
print(mix)

mix.insert(2, "true")
print(mix)

mix.remove("str2")
print(mix)

last = mix.pop()
print(last)
print(mix)

scores = [8, 0, 3, 6, 2, 6, 0, 4]
print(sorted(scores))
print(sorted(scores, reverse=True))

print(min(scores), max(scores), sum(scores))

print("2 in scores:", 2 in scores)
print("10 in scores:", 10 in scores)

scores.sort()
print(scores)

for fruit in fruits:
    print("i have a fruit", fruit)

for index, fruit in enumerate(fruits, start=1):
    # print(index,fruit)
    print(f"{index}:{fruit}")

# ====================== tuple ==========================


single = (10,)
print(type(single))

anther_tuple = 1, 2, 3
print(type(anther_tuple))
print(type(10))

print(anther_tuple[2])
print(anther_tuple[-1])
print(len(anther_tuple))

# anther_tuple[0] = 40 # при добавлении елемента получим ошибку TypeError:
# TypeError: 'tuple' object does not support item assignment
print(anther_tuple)

point = (10, 20, 30)
x, y, z = point
print(f"x:{x}, y:{y}, z:{z}")


def min_max(values):
    return min(values), max(values)


low, high = min_max([89, 0, 45, 109, 4])
print(f"min:{low}, max:{high}")
print(type(low))
print(type(high))

# ============================= dict(словарь) ===========================

person = {"name": "Sveta", "age": 17, "price": 18.65, "city": "Limassol"}
empty_dict = {}
print(person)
print(type(person))
print(len(person))
print(person["city"])
# print(person["cita"])
print(person.get("cita"))
print(person.get("cita", "not- found key"))
print(person.get("city", "not- found key"))

person['email'] = "sveta@gmail.com"
print(person)
print(person.get("email"))

person['email'] = "sveta123@gmail.com"
print(person)

del person['city']
print(person)

print("email" in person)
print("city" in person)
print(person.get("email"))

dict_any_type = {1: "Sveta", "two": 2, (0, 1): "Sveta"}
print(dict_any_type)
print("==================================")
dict_any_type[(True, False)] = True
print(dict_any_type)
print("==================================")
dict_any_type[(False, True)] = False
print(dict_any_type)

prices = {"apple": 1000, "banana": 20, "mango": 30}
for product in prices:
    print("Product:", product)
print(prices)

for product, price in prices.items():
    print(f"Product:, {product}, Price:, {price}$")

print(list(prices.values()))
print(list(prices.keys()))
print(list(prices.items()))
print(sum(prices.values()))

# =========================== set () ===============================

colors = {"red", "green", "blue", "red"}
print(colors)

empty_dict = {}
print(type(empty_dict))

empty_set = ()
print(type(empty_set))

#==================set(множество)============
colors = {"red", "blue", "yellow", "green", "blue", "red"}
print(colors)

empty_dict = {}
print(type(empty_dict))
empty_set = set()
print(type(empty_set))

unique_scores = set(scores)
print(unique_scores)