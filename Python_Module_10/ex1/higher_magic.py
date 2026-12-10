from collections.abc import Callable

Spell = Callable[[str, int], str]


def spell_combiner(spell1: Spell, spell2: Spell
                   ) -> Callable[[str, int], tuple[str, str]]:
    if not callable(spell1) or not callable(spell2):
        raise TypeError("Both spells must be callable")

    def combined(target: str, power: int) -> tuple[str, str]:
        return spell1(target, power), spell2(target, power)
    return combined


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    if not callable(base_spell):
        raise TypeError("Base spell must be callable")

    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified


def conditional_caster(condition: Callable[[str, int], bool],
                       spell: Spell) -> Spell:
    if not callable(condition) or not callable(spell):
        raise TypeError("Condition and spell must be callable")

    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return caster


def spell_sequence(spells: list[Spell]) -> Callable[[str, int], list[str]]:
    if not all(callable(spell) for spell in spells):
        raise TypeError("Every spell must be callable")

    def sequence(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]
    return sequence


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def shield(target: str, power: int) -> str:
    return f"Shield protects {target} with {power} armor"


def main() -> None:
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    first, second = combined("Dragon", 10)
    print(f"Combined spell result: {first}, {second}")

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print(f"Original: {fireball('Dragon', 10)}")
    print(f"Amplified: {mega_fireball('Dragon', 10)}")

    print("\nTesting conditional caster...")
    strong_only = conditional_caster(lambda t, p: p >= 20, fireball)
    print(f"Power 25: {strong_only('Goblin', 25)}")
    print(f"Power 5: {strong_only('Goblin', 5)}")

    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heal, shield])
    for result in sequence("Knight", 15):
        print(f"- {result}")

    print("\nTesting invalid input...")
    try:
        spell_combiner(fireball, "not a spell")  # type: ignore[arg-type]
    except TypeError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
