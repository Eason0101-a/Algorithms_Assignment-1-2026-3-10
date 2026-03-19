# 時間複雜度的實證觀察：基於Python 動態規劃之加權區間排程效能分析

Empirical Observation of Time Complexity: Performance Analysis of Weighted Interval Scheduling Based on Python

## 專案簡介

本專案實作加權區間排程（Weighted Interval Scheduling）問題。每個工作包含開始時間、結束時間與權重，目標是在工作彼此不重疊的情況下，找出總權重最大的工作集合。

本程式使用動態規劃搭配二分搜尋，將整體時間複雜度控制在 $O(n \log n)$。

## 程式功能

- 定義 Interval 類別，表示單一工作區間
- 依結束時間排序所有工作
- 透過二分搜尋找出相容工作索引 $p(i)$
- 以 DP 計算最大總權重
- 由回溯機制輸出實際被選中的工作
- 顯示時間與空間複雜度分析

## 程式邏輯

1. 排序

將所有工作按照結束時間遞增排序。

2. 相容工作查找

對於第 $i$ 個工作，使用二分搜尋找到最晚且不衝突的工作索引 $p(i)$。

3. DP 遞推

$$dp[i] = \max(w_i + dp[p(i)],\ dp[i-1])$$

- 選第 $i$ 個工作：$w_i + dp[p(i)]$
- 不選第 $i$ 個工作：$dp[i-1]$

4. 回溯

根據 choice 記錄回推，重建最終工作集合。

## 複雜度分析

| 項目 | 複雜度 |
|------|--------|
| 排序 | $O(n \log n)$ |
| 相容工作查找（每次） | $O(\log n)$ |
| DP 計算（共 n 次） | $O(n \log n)$ |
| 回溯 | $O(n)$ |
| 總時間複雜度 | $O(n \log n)$ |

空間複雜度：$O(n)$

## 範例測試資料

程式內建兩組測試資料：

- Example 1：8 筆區間資料
- Example 2：5 筆區間資料

## 範例執行結果

Example 1

- Maximum weight: 78
- Selected jobs: 4

Example 2

- Maximum weight: 220
- Selected jobs: 2

## 實際輸出

```text
============================================================
WEIGHTED INTERVAL SCHEDULING - ASSIGNMENT 1
============================================================

# EXAMPLE 1
Maximum weight: 78
Selected jobs: 4
  Job 0: [1-3] weight=10
  Job 2: [4-6] weight=20
  Job 3: [6-9] weight=30
  Job 6: [9-12] weight=18

============================================================
TIME COMPLEXITY ANALYSIS (Dynamic Programming)
============================================================

DP Approach: O(n log n)
  1. Sort intervals by end time: O(n log n)
  2. DP with binary search: O(n log n)
  3. Backtracking: O(n)

Space Complexity: O(n)
============================================================

# EXAMPLE 2
Maximum weight: 220
Selected jobs: 2
  [0-5] weight=100
  [5-10] weight=120

============================================================
```

## 專案結構

```text
.
|-- README.md
`-- weighted_interval_scheduling.py
```

## 執行方式

```bash
python weighted_interval_scheduling.py
```

## 程式特色

- 演算法正確且可回溯解集合
- 時間效率為 $O(n \log n)$
- 程式結構清楚，便於作業展示與後續擴充

## 結論

本作業成功以 Python 完成加權區間排程問題，並透過「排序 + 二分搜尋 + 動態規劃」有效求得最大總權重。根據兩組測試資料，程式皆能正確輸出最佳權重與對應工作集合，驗證方法可行且穩定。

整體而言，此實作兼顧正確性與效率，時間複雜度達到 $O(n \log n)$、空間複雜度為 $O(n)$，符合本題對效能分析與演算法設計的要求。

完成日期：2026-03-19
