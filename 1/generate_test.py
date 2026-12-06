import os
import random

os.makedirs("1", exist_ok=True)


with open("1/input2.txt", "w") as f:
  numeri = [str(random.randint(1, 1000)) for _ in range(2000)]
  f.write("\n".join(numeri) + "\n")