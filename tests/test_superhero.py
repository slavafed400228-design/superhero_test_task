from superhero import hero_work, get_height, find_tallest_hero


def test_hero_work_true():
    assert hero_work("Doctor") == True


def test_hero_work_false():
    assert hero_work("-") == False


def test_get_height():
    hero = {
        "name": "Hero 1",
        "appearance": {
            "gender": "Male",
            "height": ["-", "180 cm"]
        },
        "work": {
            "occupation": "Doctor"
        }
    }

    assert get_height(hero) == 180


def test_find_tallest_hero_with_work():
    heroes = [
        {
            "name": "Hero 1",
            "appearance": {
                "gender": "Male",
                "height": ["-", "180 cm"]
            },
            "work": {
                "occupation": "Doctor"
            }
        },
        {
            "name": "Hero 2",
            "appearance": {
                "gender": "Male",
                "height": ["-", "210 cm"]
            },
            "work": {
                "occupation": "Driver"
            }
        },
        {
            "name": "Hero 3",
            "appearance": {
                "gender": "Male",
                "height": ["-", "230 cm"]
            },
            "work": {
                "occupation": "-"
            }
        }
    ]

    result = find_tallest_hero("Male", True, heroes)

    assert result["name"] == "Hero 2"


def test_find_tallest_hero_without_work():
    heroes = [
        {
            "name": "Hero 1",
            "appearance": {
                "gender": "Male",
                "height": ["-", "180 cm"]
            },
            "work": {
                "occupation": "-"
            }
        },
        {
            "name": "Hero 2",
            "appearance": {
                "gender": "Male",
                "height": ["-", "210 cm"]
            },
            "work": {
                "occupation": "-"
            }
        },
        {
            "name": "Hero 3",
            "appearance": {
                "gender": "Male",
                "height": ["-", "230 cm"]
            },
            "work": {
                "occupation": "Doctor"
            }
        }
    ]

    result = find_tallest_hero("Male", False, heroes)

    assert result["name"] == "Hero 2"


def test_find_tallest_hero_gender():
    heroes = [
        {
            "name": "Male Hero",
            "appearance": {
                "gender": "Male",
                "height": ["-", "230 cm"]
            },
            "work": {
                "occupation": "Doctor"
            }
        },
        {
            "name": "Female Hero",
            "appearance": {
                "gender": "Female",
                "height": ["-", "180 cm"]
            },
            "work": {
                "occupation": "Doctor"
            }
        }
    ]

    result = find_tallest_hero("Female", True, heroes)

    assert result["name"] == "Female Hero"


def test_find_tallest_hero_none():
    heroes = [
        {
            "name": "Hero 1",
            "appearance": {
                "gender": "Male",
                "height": ["-", "180 cm"]
            },
            "work": {
                "occupation": "Doctor"
            }
        }
    ]

    result = find_tallest_hero("Female", True, heroes)

    assert result == None