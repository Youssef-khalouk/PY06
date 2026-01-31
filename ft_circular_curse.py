
from alchemy.grimoire import validate_ingredients, record_spell


if __name__ == "__main__":
    print("\n=== Circular Curse Breaking ===")
    print("\nTesting ingredient validation:")

    text = 'validate_ingredients("fire air"):'
    print(text, validate_ingredients("fire air"))

    text = 'validate_ingredients("dragon scales"):'
    print(text, validate_ingredients("dragon scales"))

    print("\nTesting spell recording with validation:")

    text = 'record_spell("Fireball", "fire air"):'
    print(text, record_spell("Fireball", "fire air"))

    text = 'record_spell("Dark Magic", "shadow"):'
    print(text, record_spell("Dark Magic", "shadow"))

    print("\nTesting late import technique:")

    text = 'record_spell("Lightning", "air"):'
    print(text, record_spell("Lightning", "air"))

    print("\nCircular dependency curse avoided using late imports!")
    print("All spells processed safely!")
