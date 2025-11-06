# Solid Snake - Scale AI (Chapter 2: with Ground)
# Reads input from "input.txt" and writes output to "output.txt"

def solve():
    input_file = "snakep2input.txt"
    output_file = "snp2out.txt"

    with open(input_file, "r") as f:
        t = int(f.readline().strip())
        results = []

        for case_num in range(1, t + 1):
            n = int(f.readline().strip())
            A = list(map(int, f.readline().split()))

            # Edge list: (weight, u, v)
            edges = []

            # Edges from ground (node 0) to each platform i (1-indexed)
            for i in range(n):
                edges.append((A[i], 0, i + 1))

            # Edges between adjacent platforms
            for i in range(n - 1):
                diff = abs(A[i] - A[i + 1])
                edges.append((diff, i + 1, i + 2))

            # Sort edges by ladder height
            edges.sort(key=lambda x: x[0])

            # Union-Find setup
            parent = list(range(n + 1))
            size = [1] * (n + 1)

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

            # Kruskal’s MST: track largest edge needed to connect all
            components = n + 1  # ground + n platforms
            ans = 0
            for w, u, v in edges:
                if union(u, v):
                    ans = max(ans, w)
                    components -= 1
                    if components == 1:
                        break

            results.append(f"Case #{case_num}: {ans}")

    with open(output_file, "w") as f:
        f.write("\n".join(results))

    print(f"✅ Output written to '{output_file}' successfully!")


if __name__ == "__main__":
    solve()
