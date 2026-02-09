def triple_attack(damage_one, damage_two, damage_three):
    return damage_one + damage_two + damage_three


# Не трогай код ниже этой строки

# Это первая тройная атака
attack_one = 2
attack_two = 4
attack_three = 3
first_triple_attack_damage = triple_attack(attack_one, attack_two, attack_three)

print("Получаем урон для", attack_one, attack_two, "и", attack_three, "...")
print(first_triple_attack_damage, "очков урона нанесено!")
print("=====================================")

# Это вторая тройная атака
attack_four = -1
attack_five = 10
attack_six = 5
second_triple_attack_damage = triple_attack(attack_four, attack_five, attack_six)

print("Получаем урон для", attack_four, attack_five, "и", attack_six, "...")
print(second_triple_attack_damage, "очков урона нанесено!")
print("=====================================")

def get_title(first_name, last_name, job):
        title = first_name + " " + last_name + " the " + job
        return title


# Не трогай код ниже этой строки

def test(first_name, last_name, job):
    title = get_title(first_name, last_name, job)
    print("Имя:", first_name)
    print("Фамилия:", last_name)
    print("Профессия:", job)
    print("Титул:", title)
    print("=====================================")


test("Frodo", "Baggins", "warrior")
test("Bilbo", "Baggins", "thief")
test("Gandalf", "The Grey", "wizard")
test("Aragorn", "Son of Arathorn", "ranger")

def main():
    print("Fantasy Quest загружается...")
    print("Игра запущена!")


main()

def to_celsius(f):
    return (5 / 9) * (f - 32)


## Не трогай код ниже этой строки

def test(f):
    c = round(to_celsius(f), 2)
    print(f, "градусов по Фаренгейту — это", c, "градусов по Цельсию")


test(100)
test(88)
test(104)
test(112)

def hours_to_seconds(hours):
    return hours * 60 * 60


# Не трогай код ниже этой строки

def test(hours):
    secs = hours_to_seconds(hours)
    print(hours, "часов — это", secs, "секунд")


test(10)
test(1)
test(25)
test(100)
test(33)

def become_warrior(full_name, power):
    title = f"{full_name} the warrior"
    new_power = power + 1
    return title, new_power


# Не редактируй код ниже этой строки

def test(input1, input2):
    result1, result2 = become_warrior(input1, input2)
    print(result1, "имеет уровень силы:", result2)


def main():
    test("Frodo Baggins", 5)
    test("Bilbo Baggins", 10)
    test("Gandalf The Grey", 9000)


main()