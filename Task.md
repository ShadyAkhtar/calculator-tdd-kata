# String Calculat**Requirements**:

- **Input**: A string of comma-separated numbers
- **Output**: An integer, sum of the numbers

### Examples:

| Input   | Output | Description                  |
| ------- | ------ | ---------------------------- |
| `""`    | `0`    | Empty string returns 0       |
| `"1"`   | `1`    | Single number returns itself |
| `"1,5"` | `6`    | Two numbers return their sum |

---

## Task 2: Handle Multiple Numbers

**Objective**: Allow the add method to handle any amount of numbers.

### Examples:

| Input         | Output | Description                      |
| ------------- | ------ | -------------------------------- |
| `"1,2,3,4,5"` | `15`   | Sum of multiple numbers          |
| `"10,20,30"`  | `60`   | Another multiple numbers example |

---

## Task 3: Support Newlines as Delimiters

**Objective**: Allow the add method to handle new lines between numbers (instead of commas).

### Examples:

| Input       | Output | Description                 |
| ----------- | ------ | --------------------------- |
| `"1\n2,3"`  | `6`    | Mixed newlines and commas   |
| `"4\n5\n6"` | `15`   | Only newlines as delimiters |

---

## Task 4: Support Custom Delimiters

**Objective**: Support different delimiters with a special syntax.

**Format**: `"//[delimiter]\n[numbers...]"`

### Examples:

| Input        | Output | Description            |
| ------------ | ------ | ---------------------- | ---- | ---- | ----------------- |
| `"//;\n1;2"` | `3`    | Semicolon as delimiter |
| `"//         | \n10   | 20                     | 30"` | `60` | Pipe as delimiter |

### Rules:

- The delimiter specification starts with `//`
- Followed by the delimiter character
- Then a newline `\n`
- Then the numbers separated by the custom delimiter

---

## Task 5: Handle Negative Numbers

**Objective**: Calling add with a negative number will throw an exception.

**Exception Message**: `"negative numbers not allowed: <negative_number>"`

### Examples:

| Input         | Expected Exception                      | Description               |
| ------------- | --------------------------------------- | ------------------------- |
| `"-1,2,3"`    | `"negative numbers not allowed: -1"`    | Single negative number    |
| `"1,-2,-3,4"` | `"negative numbers not allowed: -2,-3"` | Multiple negative numbers |

### Rules:

- If there are multiple negative numbers, show **all** of them in the exception message
- Separate multiple negative numbers with commas
- Throw a `ValueError` exception

---

## Task 6: Ignore Large Numbers

**Objective**: Numbers bigger than 1000 should be ignored.

### Examples:

| Input               | Output | Description                       |
| ------------------- | ------ | --------------------------------- |
| `"2,1001"`          | `2`    | 1001 is ignored, only 2 is summed |
| `"1000,1"`          | `1001` | 1000 is included (not > 1000)     |
| `"1,2,1500,3,2000"` | `6`    | Only numbers ≤ 1000 are summed    |

### Rules:

- Numbers **greater than** 1000 are ignored
- Numbers **equal to** 1000 are included
- This applies after all other processing (delimiters, negatives, etc.)

---

## Task 7: Multi-Character Delimiters

**Objective**: Delimiters can be of any length.

**Format**: `"//[delimiter]\n[numbers...]"`

### Examples:

| Input                  | Output | Description               |
| ---------------------- | ------ | ------------------------- |
| `"//[***]\n1***2***3"` | `6`    | Three-character delimiter |

### Rules:

- Use square brackets `[]` to define multi-character delimiters
- The delimiter can be any sequence of characters
- Delimiter length is not limited
