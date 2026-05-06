import requests


api = "https://akabab.github.io/superhero-api/api/all.json"


def get_heroes():
    response = requests.get(api)
    heroes = response.json()
    return heroes


def hero_work(occupation):
    if occupation is None:
        return False

    occupation = occupation.strip()

    if occupation == "":
        return False

    if occupation == "-":
        return False

    return True


def get_height(hero):
    appearance = hero.get("appearance", {})
    height_list = appearance.get("height", [])

    if len(height_list) < 2:
        return 0

    height = height_list[1]

    if not isinstance(height, str):
        return 0

    height = height.replace(" cm", "")

    if not height.isdigit():
        return 0

    return int(height)


def find_tallest_hero(gender, has_work, heroes=None):
    if heroes is None:
        if heroes is None:
            heroes = get_heroes()

    tallest_hero = None
    tallest_height = 0

    for hero in heroes:
        appearance = hero.get("appearance", {})
        hero_gender = appearance.get("gender")

        if hero_gender != gender:
            continue

        work = hero.get("work", {})
        occupation = work.get("occupation")

        if hero_work(occupation) != has_work:
            continue

        height = get_height(hero)

        if height > tallest_height:
            tallest_height = height
            tallest_hero = hero

    return tallest_hero