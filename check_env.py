import os

from dotenv import load_dotenv

load_dotenv()
p = os.getenv("DB_PASSWORD")
print("None?", p is None)
print("length:", len(p) if p else 0)
print("only ASCII:", p.isascii() if p else None)
print("no edge spaces:", p == p.strip() if p else None)