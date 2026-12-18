class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:

        if not matrix:
            return 0

        rows = len(matrix)
        cols = len(matrix[0])

        heights = [0] * cols
        max_area = 0

        for r in range(rows):

            # Build histogram heights
            for c in range(cols):
                if matrix[r][c] == "1":
                    heights[c] += 1
                else:
                    heights[c] = 0

            # Largest Rectangle in Histogram
            stack = []

            for i in range(cols + 1):

                curr_height = heights[i] if i < cols else 0

                while stack and heights[stack[-1]] > curr_height:
                    h = heights[stack.pop()]

                    width = i if not stack else i - stack[-1] - 1

                    max_area = max(max_area, h * width)

                stack.append(i)

        return max_area