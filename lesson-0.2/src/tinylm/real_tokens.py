"""Show how a real model's tokenizer splits text: OpenAI's o200k_base, used by GPT-4o and GPT-5."""
import sys

import tiktoken

encoding = tiktoken.get_encoding("o200k_base")
ids = encoding.encode(sys.argv[1])
print(len(ids), "tokens")
for token_id in ids:
    print(f"{token_id:>7}  {encoding.decode([token_id])!r}")
