"""Show the chance the tiny model gives each possible next token."""
import sys

from tinylm.model import chances, load, tokenize

model = load()
last = tokenize(sys.argv[1])[-1]
options = chances(model, last)
for word, chance in sorted(options.items(), key=lambda item: -item[1]):
    print(f"{word:10} {chance:.0%}")
