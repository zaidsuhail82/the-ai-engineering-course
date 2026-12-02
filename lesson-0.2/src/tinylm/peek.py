"""Show the chance the tiny model gives each possible next token, at a temperature."""
import sys

from tinylm.model import adjust, chances, load, tokenize

model = load()
last = tuple(tokenize(sys.argv[1])[-2:])
temperature = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
options = adjust(chances(model, last), temperature)
for word, chance in sorted(options.items(), key=lambda item: -item[1]):
    print(f"{word:10} {chance:.0%}")
