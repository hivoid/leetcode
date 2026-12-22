# algo-playground

[English](README.md) | [简体中文](README.zh-CN.md)

Personal algorithm practice library, implemented in Python and Go.
Each problem is solved independently in both languages, with unit tests
co-located next to the source code.

## Layout

```
py/     Python solutions (managed by uv)
go/     Go solutions
```

Problems are grouped by algorithm category:

```
py/arrays/p0001_two_sum.py
py/arrays/test_p0001_two_sum.py
go/arrays/p0001_two_sum.go
go/arrays/p0001_two_sum_test.go
```

Categories include: `arrays`, `strings`, `linked_list`, `stack_queue`,
`binary_tree`, `graph`, `dynamic_programming`, `greedy`, `backtracking`,
`binary_search`, `sorting`, `heap`, `trie`, ...

## Naming Convention

Each problem gets a globally unique, zero-padded sequence number
(`p0001`, `p0002`, ...) shared across both languages:

|        | Source             | Test                    |
| ------ | ------------------ | ----------------------- |
| Python | `p0001_two_sum.py` | `test_p0001_two_sum.py` |
| Go     | `p0001_two_sum.go` | `p0001_two_sum_test.go` |

Notes:

- The sequence number is a stable identifier for lookup, not a sort order.
  Numbers are never reused or reassigned.
- Test files live in the same directory as the code they test.

## Requirements

- [uv](https://docs.astral.sh/uv/) (Python toolchain & dependency management)
- Go 1.23+

## Run Tests

All languages:

```
make test
```

Python only:

```
cd py
uv run pytest # all
uv run pytest arrays/ # one category
uv run pytest -k two_sum # by keyword
```

Go only:

```
cd go
go test ./... # all
go test ./arrays/ # one category
go test ./arrays/ -run TestTwoSum
```

## Setup

Python dependencies are locked in `py/uv.lock` and restored automatically
by `uv run` / `uv sync`. No manual venv activation required.

## Adding a New Problem

1. Take the next available sequence number.
2. Create the source and test files in the matching category directory,
   in both languages:
   - `py/<category>/pXXXX_name.py` + `test_pXXXX_name.py`
   - `go/<category>/pXXXX_name.go` + `pXXXX_name_test.go`
3. Run `make test`.

## Solved Problems

| #     | Problem                     | Category    | LeetCode                                                                                                       |
| ----- | --------------------------- | ----------- | -------------------------------------------------------------------------------------------------------------- |
| p0001 | Two Sum                     | arrays      | [1. Two Sum](https://leetcode.com/problems/two-sum/)                                                           |
| p0002 | Add Two Numbers             | linked_list | [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)                                           |
| p0003 | Length Of Longest Substring | strings     | [3. Length Of Longest Substring](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) |
| p0004 | Find Median Sorted Arrays   | strings     | [4. Find Median Sorted Arrays](https://leetcode.cn/problems/median-of-two-sorted-arrays/)                      |
