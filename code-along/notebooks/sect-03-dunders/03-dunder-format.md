# Python 3 String Formatting & Custom `__format__` — Self-Study Recall Notes

## 1. Core String Formatting Methods in Python 3

| Method | Syntax Example | When to Use | Supports `__format__`? |
| :--- | :--- | :--- | :---: |
| **F-strings** (Python 3.6+) | `f"{user}: ₹{bal:,.2f}"` | Default choice; fastest, cleanest, evaluates expressions inline | Yes |
| **`str.format()`** | `"{u}: {b:.2f}".format(u=user, b=bal)` | Reusable templates stored separately from data | Yes |
| **`format()` built-in** | `format(bal, ",.2f")` | Formatting a single value programmatically | Yes |
| **Modulo (`%`)** | `"%s: %.2f" % (user, bal)` | Legacy C-style code & `logging` format strings | **No** |
| **`string.Template`** | `Template("$user").substitute(user=u)` | Untrusted / user-supplied templates (prevents code/attribute access) | **No** |

### Quick Recall Snippets
```python
# 1. F-strings (including '=' debug specifier in Python 3.8+)
name, score = "Asha", 92.456
f"{name} scored {score:.1f}%"   # 'Asha scored 92.5%'
f"{score=:.1f}"                 # 'score=92.5'

# 2. str.format()
"{1} -> {0}".format("end", "start")  # 'start -> end'

# 3. Modulo (%) — fixed C-style specifiers only (%s, %d, %f, %r)
"%s: %d" % ("Items", 5)              # 'Items: 5'

# 4. string.Template — safe $-substitution
from string import Template
Template("Hi ${name}!").substitute(name="Kiran")  # 'Hi Kiran!'
```

---

## 2. How `__format__(self, format_spec)` Works

### Execution Flow
1. Encountering `{obj:custom_spec}` in an f-string or `.format()` extracts `"custom_spec"` as a raw `str`.
2. Python calls `type(obj).__format__(obj, "custom_spec")`.
3. Omitting the colon (`f"{obj}"` or `"{}".format(obj)`) passes an empty string (`format_spec == ""`).
4. **Why `%` fails with custom specs:** The `%` operator bypasses `__format__` completely and relies solely on fixed C-style conversions (`__str__` for `%s`, `__repr__` for `%r`, etc.). Using `"%custom" % obj` raises `ValueError: unsupported format character`.

### Implementation Rules (Recall Checklist)
* **Empty spec rule:** Always handle `if not format_spec: return str(self)` so unformatted `{obj}` behaves identically to `str(obj)`.
* **Return type:** Must return a `str`; returning anything else raises `TypeError`.
* **Delegation pattern:** Forward unrecognized specifiers to an underlying built-in (`format(self.value, format_spec)`) to inherit standard width, alignment, and precision rules automatically.
* **Error convention:** Raise `ValueError` for invalid/unknown `format_spec` strings to match built-in types.

---

## 3. Complete Pattern: Custom Class with `__format__`

```python
class Money:
    def __init__(self, amount: float, currency: str = "INR"):
        self.amount = amount
        self.currency = currency

    def __str__(self) -> str:
        return f"{self.currency} {self.amount:.2f}"

    def __format__(self, format_spec: str) -> str:
        # 1. Empty spec -> default string representation
        if not format_spec:
            return str(self)

        # 2. Custom domain specifiers
        if format_spec == "symbol":
            symbols = {"INR": "₹", "USD": "$", "EUR": "€"}
            sym = symbols.get(self.currency, f"{self.currency} ")
            return f"{sym}{self.amount:,.2f}"

        if format_spec == "short":
            if self.amount >= 100_000:
                return f"{self.currency} {self.amount / 100_000:.2f}L"
            return str(self)

        # 3. Delegate standard numeric specs (e.g., ",.1f", ">10.2f") to float
        try:
            return f"{self.currency} {format(self.amount, format_spec)}"
        except ValueError as err:
            raise ValueError(f"Unknown format specifier '{format_spec}' for Money") from err


# --- Verification ---
m = Money(250_000.0, "INR")

f"{m}"                  # 'INR 250000.00'  (passes "")
f"{m:symbol}"           # '₹250,000.00'    (passes "symbol")
"{:short}".format(m)    # 'INR 2.50L'      (passes "short")
format(m, ",.1f")       # 'INR 250,000.0'  (delegates ",.1f" to float)
"%s" % m                # 'INR 250000.00'  (calls __str__, ignores __format__)
```

---

## 4. Active Recall Questions (Self-Test)
1. **Q:** What exact argument is passed to `format_spec` when evaluating `f"{obj}"`?
   * **A:** An empty string `""`.
2. **Q:** Why doesn't `"%inr" % money_obj` trigger `Money.__format__(money_obj, "inr")`?
   * **A:** The `%` operator predates PEP 3101 (Advanced String Formatting), bypasses `__format__`, and only accepts a fixed set of C-style type characters (`s`, `d`, `f`, `r`, etc.).
3. **Q:** What exception should `__format__` raise if given an unrecognized specifier?
   * **A:** `ValueError`.
4. **Q:** How do you let a wrapper class automatically support standard padding, alignment, and decimal precision without parsing `format_spec` manually?
   * **A:** Delegate `format_spec` to the wrapped attribute using `format(self.attr, format_spec)`.
