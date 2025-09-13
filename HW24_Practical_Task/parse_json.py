import sys, json

DEFAULT = '''
{
  "product_name": "Acme X1",
  "release_date": "2025-09-10",
  "screen_size": "15-inch",
  "processor_speed": "3.2 GHz",
  "price": 1200
}
'''

def read_input():
    # 1) dari stdin (pipe)
    if not sys.stdin.isatty():
        data = sys.stdin.read().strip()
        if data:
            return data
    # 2) dari argumen file
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            return f.read()
    # 3) fallback default
    return DEFAULT

raw = read_input()

try:
    data = json.loads(raw)
except json.JSONDecodeError as e:
    print("JSON parse error:", e)
    sys.exit(1)

print("Product Name:", data["product_name"])
print("Price:", data["price"])
