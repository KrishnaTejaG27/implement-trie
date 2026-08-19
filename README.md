# Implement Trie (Prefix Tree)

Python implementation of the **Implement Trie (Prefix Tree)** problem using a Trie data structure.

## Problem

Implement a Trie that supports three operations:

```text
insert(word)
search(word)
startsWith(prefix)
```

The Trie stores characters in a tree-like structure and allows efficient word and prefix searches.

---

## Example

```python
trie = Trie()

trie.insert("apple")

trie.search("apple")
# True

trie.search("app")
# False

trie.startsWith("app")
# True
```

---

## Approach

Each Trie node contains:

```python
children
is_end
```

### `children`

A dictionary containing the next characters.

### `is_end`

Indicates whether a complete word ends at that node.

For example, after inserting:

```text
apple
```

the structure is conceptually:

```text
root
 |
 a
 |
 p
 |
 p
 |
 l
 |
 e*
```

`*` indicates that `is_end = True`.

---

## Insert

For every character in the word:

1. Check whether the character already exists.
2. If it doesn't exist, create a new Trie node.
3. Move to the next node.
4. Mark the final node as the end of a word.

---

## Search

Traverse the Trie character by character.

If a character doesn't exist:

```text
False
```

If all characters exist, return the final node's:

```text
is_end
```

This ensures that a prefix isn't incorrectly considered a complete word.

---

## startsWith

Traverse the Trie using the prefix.

If every character exists:

```text
True
```

Unlike `search()`, `startsWith()` does not require `is_end` to be true.

---

## Complexity Analysis

Let `L` be the length of the word or prefix.

### Insert

```text
O(L)
```

### Search

```text
O(L)
```

### startsWith

```text
O(L)
```

### Space

If `N` characters are inserted across all words, the Trie requires up to:

```text
O(N)
```

nodes, depending on how many prefixes are shared.

---

## Key Concepts

- Trie
- Prefix Tree
- Tree Data Structure
- Character-Based Search
- Prefix Matching
- Dictionary / Hash Map

---

## Applications

Tries are commonly used for:

- Autocomplete
- Search suggestions
- Spell checking
- Dictionary lookup
- Prefix matching
- Word games

---

## Files

```text
solution.py
test_solution.py
README.md
```

---

## Run

Run the example:

```
python3 solution.py
```

Run the tests:

```
python3 test_solution.py
```

---

## Status

Completed
