class Hero:
    MAX_HP = 100

    def __init__(self, name: str) -> None:
        self.name: str = name
        self.hp: int = self.MAX_HP
        self.inventory: list[str] = []
        self.is_alive: bool = True

    def take_damage(self, amount: int) -> None:
        if not 0 < amount <= 100:
            raise ValueError("Amount must be between 1 and 100")

        self.hp = max(0, self.hp - amount)

        if self.hp <= 0:
            self.is_alive = False

    def heal(self, amount: int) -> None:
        if not 0 < amount <= 100:
            raise ValueError("Amount must be between 1 and 100")

        if not self.is_alive:
            print(f"{self.name} is dead")
            return

        self.hp = min(self.MAX_HP, self.hp + amount)

    def add_item(self, item: str) -> None:
        self.inventory.append(item)

    def get_status(self) -> str:
        status = "alive" if self.is_alive else "dead"

        return (
            f"Hero name: {self.name}\n"
            f"Health: {self.hp}\n"
            f"Inventory: {self.inventory}\n"
            f"Status: {status}"
        )


if __name__ == "__main__":
    manas = Hero("Manas")
    print(f"=== {manas.name}'s adventure ===")
    print(f"Starting health: {manas.hp}/{manas.MAX_HP} HP")

    manas.take_damage(30)
    print(f"After damage:    {manas.hp}/{manas.MAX_HP} HP")

    manas.heal(40)
    print(f"After healing:   {manas.hp}/{manas.MAX_HP} HP")

    manas.add_item("Sword")
    print(f"Picked up:       {manas.inventory[-1]}")

    print("\n=== Final status ===")
    print(manas.get_status())
