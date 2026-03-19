"""
Assignment 1: Weighted Interval Scheduling
Advanced Algorithm - Greedy Algorithm & Dynamic Programming

This module implements the Weighted Interval Scheduling problem using:
1. Dynamic Programming Approach
2. Greedy Approach for comparison
3. Time Complexity Analysis for each approach
"""

from typing import List, Tuple


class Interval:
    """
    表示一个带权重的区间/工作。
    Represents a weighted interval/job with start time, end time, and weight.
    
    Attributes:
        start (int): 开始时间
        end (int): 结束时间
        weight (int): 权重/价值
        index (int): 原始索引，用于追踪
    """
    
    def __init__(self, start: int, end: int, weight: int, index: int = 0):
        self.start = start
        self.end = end
        self.weight = weight
        self.index = index
    
    def __lt__(self, other):
        """按结束时间排序"""
        return self.end < other.end
    
    def __repr__(self):
        return f"Interval(start={self.start}, end={self.end}, weight={self.weight})"


class WeightedIntervalScheduling:
    """
    加权区间调度问题的求解器
    Solver for Weighted Interval Scheduling Problem
    
    Problem Statement:
    给定n个工作，每个工作有开始时间、结束时间和权重。
    选择一个不重叠的工作集合，使得总权重最大。
    
    Given n jobs, each with start time, end time, and weight,
    select a subset of non-overlapping jobs to maximize total weight.
    """
    
    def __init__(self, intervals: List[Interval]):
        """
        初始化调度器
        Initialize scheduler with intervals.
        
        Args:
            intervals: List of Interval objects
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.intervals = intervals
        self.n = len(intervals)
        # 按结束时间排序
        self.sorted_intervals = sorted(intervals)
        self.dp_table = None
        self.choice = None
    
    def find_latest_compatible_job(self, job_index: int) -> int:
        """
        找到与第i个工作不重叠的最晚结束的工作
        Find the latest job that doesn't overlap with job at job_index.
        
        Using binary search for efficiency.
        Jobs don't overlap if: end[j] <= start[i]
        
        Args:
            job_index: Index of current job (in sorted intervals)
        
        Returns:
            Index of latest compatible job, or -1 if none exists
            
        Time Complexity: O(log n) - Binary search
        Space Complexity: O(1)
        """
        current_job = self.sorted_intervals[job_index]
        
        # 二分查找最晚的结束时间 <= current_job.start
        left, right = 0, job_index - 1
        result = -1
        
        while left <= right:
            mid = (left + right) // 2
            if self.sorted_intervals[mid].end <= current_job.start:
                result = mid
                left = mid + 1
            else:
                right = mid - 1
        
        return result
    
    def solve_dp(self) -> Tuple[int, List[Interval]]:
        """
        使用动态规划求解加权区间调度问题
        Solve using Dynamic Programming approach.
        
        DP Recurrence:
        dp[i] = max(weight[i] + dp[p(i)], dp[i-1])
        where p(i) is latest job compatible with job i
        
        Returns:
            Tuple of (maximum_weight, list_of_selected_intervals)
            
        Time Complexity: O(n log n)
            - O(n log n): Sorting intervals
            - O(n log n): DP computation with binary search O(log n) for each job
            
        Space Complexity: O(n)
            - dp array: O(n)
            - parent tracking: O(n)
        """
        if self.n == 0:
            return 0, []
        
        # Initialize DP arrays
        self.dp_table = [0] * (self.n + 1)
        self.choice = [-1] * (self.n + 1)
        
        # 计算dp值
        for i in range(1, self.n + 1):
            # 找到兼容的前一个工作
            latest_compatible_idx = self.find_latest_compatible_job(i - 1) + 1
            
            # 获取当前工作的权重
            current_weight = self.sorted_intervals[i - 1].weight
            
            # 两种选择：包含当前工作 or 不包含
            include_current = current_weight + self.dp_table[latest_compatible_idx]
            exclude_current = self.dp_table[i - 1]
            
            if include_current > exclude_current:
                self.dp_table[i] = include_current
                self.choice[i] = latest_compatible_idx
            else:
                self.dp_table[i] = exclude_current
                self.choice[i] = -1
        
        max_weight = self.dp_table[self.n]
        
        # 回溯找出选中的工作
        selected = self._backtrack_dp()
        
        return max_weight, selected
    
    def _backtrack_dp(self) -> List[Interval]:
        """
        从DP表回溯得到选中的工作列表
        Backtrack from DP table to get selected jobs.
        
        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        selected = []
        i = self.n
        
        while i > 0:
            if self.choice[i] != -1:
                selected.append(self.sorted_intervals[i - 1])
                i = self.choice[i]
            else:
                i = i - 1
        
        return sorted(selected, key=lambda x: x.index)
    

    
    def print_time_complexity_analysis(self):
        """Print time complexity analysis"""
        print("\n" + "="*60)
        print("TIME COMPLEXITY ANALYSIS (Dynamic Programming)")
        print("="*60)
        print("\nDP Approach: O(n log n)")
        print("  1. Sort intervals by end time: O(n log n)")
        print("  2. DP with binary search: O(n log n)")
        print("  3. Backtracking: O(n)")
        print("\nSpace Complexity: O(n)")
        print("="*60)


def main():
    """主程序 - 演示完整实现"""
    print("\n" + "="*60)
    print("WEIGHTED INTERVAL SCHEDULING - ASSIGNMENT 1")
    print("="*60)
    
    # 示例 1
    print("\n# EXAMPLE 1")
    sample_data = [
        (1, 3, 10),
        (2, 5, 15),
        (4, 6, 20),
        (6, 9, 30),
        (5, 10, 25),
        (8, 11, 22),
        (9, 12, 18),
        (3, 8, 12),
    ]
    
    intervals = [Interval(start, end, weight, idx) 
                 for idx, (start, end, weight) in enumerate(sample_data)]
    
    scheduler = WeightedIntervalScheduling(intervals)
    max_weight, selected = scheduler.solve_dp()
    
    print(f"Maximum weight: {max_weight}")
    print(f"Selected jobs: {len(selected)}")
    for job in selected:
        print(f"  Job {job.index}: [{job.start}-{job.end}] weight={job.weight}")
    
    scheduler.print_time_complexity_analysis()
    
    # 示例 2
    print("\n# EXAMPLE 2")
    test_intervals = [
        Interval(0, 5, 100, 0),
        Interval(1, 3, 50, 1),
        Interval(3, 8, 70, 2),
        Interval(5, 10, 120, 3),
        Interval(8, 12, 60, 4),
    ]
    
    scheduler2 = WeightedIntervalScheduling(test_intervals)
    max_weight, selected = scheduler2.solve_dp()
    
    print(f"Maximum weight: {max_weight}")
    print(f"Selected jobs: {len(selected)}")
    for job in selected:
        print(f"  [{job.start}-{job.end}] weight={job.weight}")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
