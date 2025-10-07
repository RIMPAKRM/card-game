import random


class Card:
    def __init__(self, name, defence, damage, feature, hp=20):
        self.name = name
        self.defence = defence
        self.damage = damage
        self.feature = feature
        self.hp = hp
        self.status = "normal"

    def apply_bonus(self, bonus):
        self.damage += bonus
        self.status = "buffed"

    def apply_debuff(self, penalty):
        self.defence -= penalty
        self.status = "debuffed"

    def attack(self, other):
        effective_damage = max(0, self.damage - other.defence)
        other.hp -= effective_damage
        print(f"{self.name} атакует {other.name} и наносит {effective_damage} урона! HP {other.name}: {other.hp}")

    def describe(self):
        return f"{self.name} | HP: {self.hp} DMG: {self.damage} DEF: {self.defence} FEATURE: {self.feature} STATUS: {self.status}"


class TerrainCard:
    def __init__(self, terrain_type, affinity_map):
        self.terrain_type = terrain_type
        self.affinity_map = affinity_map

    def affect(self, card):
        if card.feature in self.affinity_map:
            bonus = self.affinity_map[card.feature]
            card.apply_bonus(bonus)
            print(f"{card.name} получает бонус от {self.terrain_type}: +{bonus} урона.")
        else:
            card.apply_debuff(2)
            print(f"{card.name} не совместим с {self.terrain_type} и получает дебаф: -2 защиты.")


class GameManager:
    def __init__(self):
        self.heroes = self.create_heroes()
        self.terrains = self.create_terrains()
        self.selected_hero = None
        self.enemy_hero = None
        self.active_terrain = None
        self.turn_counter = 1

    def create_heroes(self):#можно добавить своих
        return [#имя, защита, урон, предрасположеность, здоровье
            Card("Огненный дракон", 6, 9, "fire", hp=39),
            Card("Ледяной рыцарь", 9, 6, "ice", hp=45),
            Card("Лесной страж", 6, 7, "forest", hp=36),
            Card("Теневой ассасин", 3, 11, "shadow", hp=30),
            Card("Пылающий элементаль", 5, 8, "fire", hp=33),
            Card("Северный шаман", 7, 6, "ice", hp=42),
            Card("Древний друид", 6, 7, "forest", hp=39),
            Card("Призрак бездны", 4, 10, "shadow", hp=33)
        ]

    def create_terrains(self):#можно содавать любое ландшафты и приписывать им предрасположенность
        terrain_names = {
            "fire": ["вулкан", "лавовое поле", "пепельная равнина", "огненная трещина", "сердце магмы"],
            "ice": ["тундра", "ледник", "замёрзшее озеро", "снежная буря", "цитадель холода"],
            "forest": ["роща", "древний лес", "мшистая чаща", "корни великого древа", "лес духов"],
            "shadow": ["бездна", "тёмные руины", "проклятая долина", "тень забвения", "храм теней"]
        }

        terrains = []
        for feature, names in terrain_names.items():
            for name in names:
                bonus = random.randint(1, 5)
                terrains.append(TerrainCard(name, {feature: bonus}))
        return terrains

    def choose_hero(self):
        options = random.sample(self.heroes, 3)
        print("Выбери героя:")
        for i, h in enumerate(options):
            print(f"{i + 1}. {h.describe()}")
        try:
            choice = int(input("Номер героя: ")) - 1
            self.selected_hero = options[choice]
        except (ValueError, IndexError):
            self.selected_hero = random.choice(options)
            print(f"Неверный ввод. Выбран случайно: {self.selected_hero.name}")

        enemy_pool = [h for h in self.heroes if h != self.selected_hero]
        self.enemy_hero = random.choice(random.sample(enemy_pool, 3))
        print(f"\nПротивнику выпал герой: {self.enemy_hero.name}")
        print(self.enemy_hero.describe())

    def choose_terrain(self):
        if self.turn_counter % 2 == 1:
            options = random.sample(self.terrains, 3)
            print("Выбери рельеф:")
            for i, t in enumerate(options):
                bonus = list(t.affinity_map.values())[0]
                print(f"{i + 1}. {t.terrain_type} — бонус: {bonus}")
            try:
                choice = int(input("Номер рельефа: ")) - 1
                self.active_terrain = options[choice]
            except (ValueError, IndexError):
                self.active_terrain = random.choice(options)
                print(f"Неверный ввод. Выбран случайно: {self.active_terrain.terrain_type}")
        else:
            options = random.sample(self.terrains, 3)
            best_terrain = None
            best_bonus = -float("inf")
            for terrain in options:
                bonus = terrain.affinity_map.get(self.enemy_hero.feature, -2)
                if bonus > best_bonus:
                    best_bonus = bonus
                    best_terrain = terrain
            self.active_terrain = best_terrain
            print(f"Противник выбрал рельеф: {self.active_terrain.terrain_type} — {'бонус: ' + str(best_bonus) if best_bonus > 0 else 'дебаф'}")

    def apply_terrain(self):
        print(f"\nАктивный рельеф: {self.active_terrain.terrain_type}")
        self.active_terrain.affect(self.selected_hero)
        self.active_terrain.affect(self.enemy_hero)

    def play_turn(self):
        self.choose_terrain()
        self.apply_terrain()
        self.selected_hero.attack(self.enemy_hero)
        if self.enemy_hero.hp > 0:
            self.enemy_hero.attack(self.selected_hero)
        print("\nСостояние:")
        print(self.selected_hero.describe())
        print(self.enemy_hero.describe())
        self.active_terrain = None
        self.turn_counter += 1

    def play_game(self):
        self.choose_hero()
        while self.selected_hero.hp > 0 and self.enemy_hero.hp > 0:
            print(f"\n=== Ход {self.turn_counter} ===")
            self.play_turn()

        print("\n=== Итоги ===")
        if self.selected_hero.hp <= 0 and self.enemy_hero.hp <= 0:
            print("Оба героя пали. Ничья!")
        elif self.selected_hero.hp <= 0:
            print(f"{self.selected_hero.name} побеждён. Победа противника!")
        else:
            print(f"{self.enemy_hero.name} побеждён. Победа игрока!")


if __name__ == "__main__":
    game = GameManager()
    game.play_game()
