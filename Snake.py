# Solid Snake - Scale AI Problem
# Reads from "input.txt", writes to "output.txt"

def solve():
    input_file = "snakes2input.txt"
    output_file = "snake_scales_output.txt"

    with open(input_file, "r") as f:
        t = int(f.readline().strip())
        results = []

        for case_num in range(1, t + 1):
            n = int(f.readline().strip())
            A = list(map(int, f.readline().split()))

            if n == 1:
                results.append(f"Case #{case_num}: 0")
                continue

            # Build edge list (i, j, weight)
            edges = []
            for i in range(n - 1):
                diff = abs(A[i] - A[i + 1])
                edges.append((diff, i, i + 1))

            # Sort by ladder height
            edges.sort(key=lambda x: x[0])

            # Union-Find setup
            parent = list(range(n))
            size = [1] * n

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            def union(a, b):
                ra, rb = find(a), find(b)
                if ra == rb:
                    return False
                if size[ra] < size[rb]:
                    ra, rb = rb, ra
                parent[rb] = ra
                size[ra] += size[rb]
                return True

            connected = 1
            ans = 0
            for diff, i, j in edges:
                if union(i, j):
                    ans = max(ans, diff)
                    connected += 1
                    if connected == n:
                        break

            results.append(f"Case #{case_num}: {ans}")

    with open(output_file, "w") as f:
        f.write("\n".join(results))

    print(f"✅ Output written to '{output_file}' successfully!")


if __name__ == "__main__":
    solve()
