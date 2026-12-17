import os

TEXT = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 50g water, 150g cold milk, 10g simple syrup, 90g ice.
1. Sift matcha into a bowl. Add 50g water at 75C and whisk fast in a W motion for 20 seconds, until smooth and lightly frothy.
2. Stir syrup into the cold milk in a tall glass, then add the ice.
3. Pour matcha slowly over the back of a spoon so it layers on top; stir before drinking.
Tip: 75C water, never boiling, keeps matcha sweet and vivid instead of bitter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
print(len(TEXT), "characters")
