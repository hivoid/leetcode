# algo-playground

[English](README.md) | [简体中文](README.zh-CN.md)

个人算法刷题库，使用 Python 和 Go 双语言实现。

每道题在两种语言下独立求解，单元测试文件与源码同目录存放。

## 目录结构

```
py/     Python 解法（由 uv 管理）
go/     Go 解法
```

题目按算法分类归档：

```
py/arrays/p0001_two_sum.py
py/arrays/test_p0001_two_sum.py
go/arrays/p0001_two_sum.go
go/arrays/p0001_two_sum_test.go
```

分类包括：`arrays`、`strings`、`linked_list`、`stack_queue`、
`binary_tree`、`graph`、`dynamic_programming`、`greedy`、`backtracking`、
`binary_search`、`sorting`、`heap`、`trie` 等。

## 命名约定

每道题拥有一个全局唯一、零填充的序号（`p0001`、`p0002`…），
两种语言共享同一序号：

|        | 源码               | 测试                    |
| ------ | ------------------ | ----------------------- |
| Python | `p0001_two_sum.py` | `test_p0001_two_sum.py` |
| Go     | `p0001_two_sum.go` | `p0001_two_sum_test.go` |

说明：

- 序号是用于查找的**稳定标识**，不代表排序；序号一经分配永不复用、永不重排。
- 测试文件与被测源码存放在同一目录。

## 环境要求

- [uv](https://docs.astral.sh/uv/)（Python 工具链与依赖管理）
- Go 1.23+

## 运行测试

全部语言：

```
make test
```

仅 Python：

```
cd py
uv run pytest              # 全部
uv run pytest arrays/      # 单分类
uv run pytest -k two_sum   # 按关键字搜题
```

仅 Go：

```
cd go
go test ./...              # 全部
go test ./arrays/          # 单分类
go test ./arrays/ -run TestTwoSum
```

## 环境初始化

Python 依赖锁定在 `py/uv.lock`，由 `uv run` / `uv sync` 自动还原，
无需手动激活虚拟环境。

## 新增一道题

1. 取下一个可用序号。
2. 在对应分类目录下创建源码与测试文件（两种语言各一套）：
   - `py/<分类>/pXXXX_题目名.py` + `test_pXXXX_题目名.py`
   - `go/<分类>/pXXXX_题目名.go` + `pXXXX_题目名_test.go`
3. 运行 `make test`。

## 已完成题目

| 序号  | 题目                                                  | 分类        | LeetCode                                                                                                |
| ----- | ----------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------- |
| p0001 | 两数之和（Two Sum）                                   | arrays      | [1. 两数之和](https://leetcode.cn/problems/two-sum/)                                                    |
| p0002 | 两数相加（Add Two Numbers）                           | linked_list | [2. 两数相加](https://leetcode.cn/problems/add-two-numbers/)                                            |
| p0003 | 无重复字符的最长子串（Length Of Longest Substring）   | strings     | [3. 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) |
| p0004 | 寻找两个正序数组的中位数（Find Median Sorted Arrays） | strings     | [4. 寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays/)                |
