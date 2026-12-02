import os

TEXT = "One kilo of pizza, 110 g of protein. Greek-yogurt crust, double mozzarella, chicken — crisp from your oven in 20 minutes. Cheesy, zero guilt. Bake it tonight!"
assert 1 <= len(TEXT) <= 160, len(TEXT)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
