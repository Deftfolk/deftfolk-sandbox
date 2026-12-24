# deftfolk-sandbox
Public test repository for Deftfolk spikes. Holds no secrets or private code.

## Usage

`src/greet.py` offers these public functions:

- `greet(name)` — returns a friendly greeting for `name`.
  ```python
  >>> greet("Ada")
  'Hello, Ada!'
  ```
- `farewell(name)` — returns a friendly goodbye for `name`; rejects an empty name.
  ```python
  >>> farewell("Ada")
  'Goodbye, Ada!'
  ```
- `shout(name)` — returns an uppercase greeting for `name`; rejects an empty name.
  ```python
  >>> shout("Ada")
  'HELLO, ADA!'
  ```
- `whisper(name)` — returns a lowercase greeting for `name`; rejects an empty or whitespace-only name.
  ```python
  >>> whisper("Ada")
  'hello, ada...'
  ```
- `count_vowels(text)` — returns the number of vowels (a, e, i, o, u, case-insensitive) in `text`.
  ```python
  >>> count_vowels("Hello")
  2
  ```
- `reverse_words(text)` — returns `text` with its whitespace-separated words in reverse order.
  ```python
  >>> reverse_words("hello world")
  'world hello'
  ```
- `truncate(text, width)` — returns `text` shortened to `width` characters with a trailing ellipsis; `width` must be at least 4.
  ```python
  >>> truncate("hello world", 8)
  'hello...'
  ```

## Tests

Run the test suite with:

```
python -m unittest discover -s tests -t .
```
