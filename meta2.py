from collections import deque

def solve():
    input_file = "zone_in_input.txt"
    output_file = "output_meta2.txt"

    with open(input_file, "r") as f:
        data = f.read().strip().splitlines()

    t = int(data[0])
    line_idx = 1
    results = []

    for case_num in range(1, t + 1):
        R, C, S = map(int, data[line_idx].split())
        line_idx += 1
        grid = data[line_idx: line_idx + R]
        line_idx += R

        dist = [[-1] * C for _ in range(R)]
        q = deque()

        # Step 1: Multi-source BFS initialization
        for r in range(R):
            for c in range(C):
                if grid[r][c] == '#':
                    dist[r][c] = 0
                    q.append((r, c))
                elif r == 0 or c == 0 or r == R - 1 or c == C - 1:
                    # boundary counts as wall
                    dist[r][c] = 0
                    q.append((r, c))

        # Step 2: BFS to compute distance from nearest wall/boundary
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        while q:
            r, c = q.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < R and 0 <= nc < C and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))

        # Step 3: Mark safe cells (distance ≥ S + 1)
        safe = [[False] * C for _ in range(R)]
        for r in range(R):
            for c in range(C):
                if dist[r][c] >= S + 1:
                    safe[r][c] = True

        # Step 4: Find largest connected region of safe cells
        visited = [[False] * C for _ in range(R)]
        largest = 0

        for r in range(R):
            for c in range(C):
                if safe[r][c] and not visited[r][c]:
                    q = deque([(r, c)])
                    visited[r][c] = True
                    size = 0
                    while q:
                        cr, cc = q.popleft()
                        size += 1
                        for dr, dc in dirs:
                            nr, nc = cr + dr, cc + dc
                            if 0 <= nr < R and 0 <= nc < C and safe[nr][nc] and not visited[nr][nc]:
                                visited[nr][nc] = True
                                q.append((nr, nc))
                    largest = max(largest, size)

        results.append(f"Case #{case_num}: {largest}")

    # Step 5: Write output to file
    with open(output_file, "w") as f:
        f.write("\n".join(results))

    print(f"✅ Output written to '{output_file}' successfully!")


if __name__ == "__main__":
    solve()
