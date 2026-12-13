# Week 1: Python Engineering (Async LLM Client)

## Goal
Build a typed, validated, retry-safe async LLM client package. Day 1 focus: type hints and Pydantic models.

---

## Concepts learned

### 1. Type hints
Python lets you annotate types, but **does not enforce them at runtime**.

```python
def add(a: int, b: int) -> int:
    return a + b

add("x", "y")   # still runs, hints are only notes
```

Hints help editors, readers and tools. Pydantic is the tool that turns them into real checks.

### 2. Pydantic and `BaseModel`
Pydantic validates data against type hints when an object is created. A model class inherits from `BaseModel`:

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

User(name="Sekhar", age=25)      # works
User(name="Sekhar", age="25")    # works, "25" is converted to 25 (coercion)
User(name="Sekhar", age="abc")   # ValidationError
```

- Inheriting `BaseModel` gives the class an auto-generated, validating constructor (no `__init__` needed).
- Invalid data fails **at the point it enters the program**, so a bad object can never exist.
- .NET comparison: DTO class with DataAnnotations / FluentValidation built in.

### 3. Required vs optional fields
- No default value → **required**.
- A default value → **optional**.
- `str | None = None` → optional and allowed to be `None`.

```python
class Example(BaseModel):
    prompt: str                    # required
    temperature: float = 0.7       # optional, default 0.7
    system: str | None = None      # optional, may be None
```

### 4. Coercion
Pydantic tries to convert values to the declared type.

| Input | Declared type | Result |
|-------|---------------|--------|
| `"0.2"` | `float` | `0.2` |
| `"5"` | `int` | `5` |
| `"hot"` | `float` | ValidationError |

### 5. `Field(...)` for rules and defaults
`Field` attaches defaults and constraints to a single field.

```python
from pydantic import BaseModel, Field

class LLMRequest(BaseModel):
    prompt: str = Field(min_length=1)
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=256, gt=0)
```

| Constraint | Meaning |
|-----------|---------|
| `gt` / `ge` | greater than / greater than or equal |
| `lt` / `le` | less than / less than or equal |
| `min_length` / `max_length` | text (or list) length limits |
| `default` | value used when not provided |
| `description` | documentation text for the field |

### 6. `ValidationError`
Raised when data breaks a rule. The message gives the model, the field and the reason.

```python
from pydantic import ValidationError

try:
    LLMRequest(prompt="", temperature=5)
except ValidationError as e:
    print(e.errors())   # list of dicts: field (loc), message (msg), type
```

### 7. Custom validation with `field_validator`
Use it for rules that `Field` can't express. Example: `min_length=1` still accepts `"   "` (spaces only), so add a check.

```python
from pydantic import BaseModel, Field, field_validator

class LLMRequest(BaseModel):
    prompt: str = Field(min_length=1)

    @field_validator("prompt")
    @classmethod
    def prompt_not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("prompt cannot be blank")
        return v
```
### 8. Converting to and from dict / JSON

**Python's built-in `json` module** (the `s` means *string*):

| Function | Direction |
|----------|-----------|
| `json.dumps(obj)` | dict → JSON **string** |
| `json.dump(obj, file)` | dict → JSON **file** |
| `json.loads(text)` | JSON string → dict |
| `json.load(file)` | JSON file → dict |

**Pydantic methods** (inherited from `BaseModel`, no extra import needed):

| Method | Direction | Result |
|--------|-----------|--------|
| `req.model_dump()` | model → dict | Python `dict` (not JSON) |
| `req.model_dump_json()` | model → JSON string | `str` |
| `Model.model_validate(d)` | dict → model | validated object |
| `Model.model_validate_json(s)` | JSON string → model | validated object |

```python
req = LLMRequest(prompt="Hi")

d = req.model_dump()          # {'prompt': 'Hi', 'temperature': 0.7, 'max_tokens': 256}
j = req.model_dump_json()     # '{"prompt":"Hi","temperature":0.7,"max_tokens":256}'

LLMRequest.model_validate(d)                                   # dict -> model
LLMRequest.model_validate_json('{"prompt": "Hi"}')             # JSON string -> model
LLMRequest.model_validate({"prompt": ""})                      # ValidationError
```

**Key points**
- `model_dump()` gives a **dict**, not JSON. In Pydantic, "dump" means "extract the data out of the object".
- Pydantic has **no method that writes to a file**. Write the JSON string yourself:

```python
from pathlib import Path

Path("request.json").write_text(req.model_dump_json(indent=2))        # save
req = LLMRequest.model_validate_json(Path("request.json").read_text())  # load
```

- Instance methods are called on an object (`req.model_dump()`); class methods are called on the class (`LLMRequest.model_validate(...)`).

**Where it's used in the LLM client**
```python
req = LLMRequest(prompt="Explain async in one line")        # validated request
response = await client.post(url, json=req.model_dump())    # send: model -> dict -> JSON body
result = LLMResponse.model_validate(response.json())        # receive: JSON -> validated model
```
`model_dump` takes data out toward the API, and `model_validate` brings API data in safely.

```
**Sending to an API with HTTPX**
```python
response = await client.post(url, json=req.model_dump())
```
- `json=` expects a **dict**. HTTPX converts it to JSON itself.
- If you pass `model_dump_json()` (already a string) to `json=`, HTTPX encodes it a second time and sends a quoted string instead of a JSON object, so the API would reject it.
- If you already have a JSON string, send it with `content=` and set the header yourself:
```python
response = await client.post(
    url,
    content=req.model_dump_json(),
    headers={"Content-Type": "application/json"},
)
```

### 9. Nested models
Models can contain other models. This is how API responses are usually shaped.

```python
class Usage(BaseModel):
    prompt_tokens: int
    completion_tokens: int

class LLMResponse(BaseModel):
    text: str
    model: str
    usage: Usage

resp = LLMResponse.model_validate({
    "text": "Hello!",
    "model": "demo-model",
    "usage": {"prompt_tokens": 5, "completion_tokens": 3},
})
resp.usage.completion_tokens   # 3
```

### 10. Project structure and imports
```
week-01-python-async/
├── .venv/                 # not committed
├── requirements.txt
└── src/
    └── llm_client/
        ├── __init__.py    # marks the folder as a package (exact name matters)
        └── models.py      # Pydantic models
```

- `llm_client` is just a folder name (lowercase, underscores, no hyphens).
- `__init__.py` is the only name with special meaning.
- Import path mirrors folders: `from src.llm_client.models import LLMRequest`.
- Environment setup details are in [PYTHON_SETUP.md](../PYTHON_SETUP.md).

---

## What I built
- Virtual environment and installed dependencies (`requirements.txt`).
- `src/llm_client/models.py` with `LLMRequest` (prompt, temperature, max_tokens) and validation rules.
- Tested valid input, coercion and failing inputs in the Python shell.

---

## Mistakes / things that confused me
- `ImportError: cannot import name 'LLMRequest'`: `models.py` was empty because the code wasn't saved. Fix: paste the code, **save (Ctrl+S)**, restart `python`.
- The `NameError` lines after it were a side effect of the failed import.
- A Python shell that's already open does **not** see file edits; restart it.
- `git add` failed from inside the week folder because the file was in the repo root: check the current folder with `dir` first.
- Venv activation lasts only for that terminal window; activate again in each new window.

---

## Interview questions I can now answer
1. What is the difference between a type hint and runtime validation in Python?
2. What does Pydantic's `BaseModel` do, and why use it for LLM API data?
3. What is coercion? Give an example.
4. How do you make a Pydantic field required vs optional?
5. What do `ge`, `le`, `gt`, `min_length` do in `Field`?
6. When would you use `field_validator` instead of `Field` constraints?
7. How do you convert a model to a dict or JSON, and back?
8. Why use a virtual environment, and what does `requirements.txt` do?
9. What is the purpose of `__init__.py`?

---

## Revision cheat-sheet
- Type hints are notes in plain Python; Pydantic enforces them.
- `BaseModel` + type hints = automatic validation on object creation.
- No default = required; default = optional; `X | None = None` = nullable optional.
- `Field(default=, ge=, le=, gt=, min_length=)` adds rules per field.
- `model_dump()` / `model_validate()` convert between models and dicts or JSON.
- `json.dumps` → string, `json.dump` → file. Pydantic: `model_dump()` → dict, `model_dump_json()` → JSON string, `model_validate()` → back to a validated model.
- HTTPX: `json=` takes a dict (`model_dump()`); for a JSON string use `content=` with a `Content-Type: application/json` header.

---

## Hours spent / Status
- Hours: 
- Status: in progress