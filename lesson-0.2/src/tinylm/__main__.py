import sys

from tinylm.model import generate, load

prompt = sys.argv[1]
temperature = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
print(generate(load(), prompt, temperature, seed))
