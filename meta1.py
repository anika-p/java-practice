# Chef Alfredo's Wedding Dishes Problem with File Handling
# Reads input from "input.txt" and writes output to "output.txt"

def solve():
    # ---------- FILE MANAGEMENT ----------
    input_filename = "warm_up_input.txt"
    output_filename = "output.txt"

    # Read all input numbers from the file
    with open(input_filename, "r") as infile:
        data = list(map(int, infile.read().strip().split()))

    it = iter(data)
    T = next(it)
    out_lines = []

    # ---------- PROCESS EACH TEST CASE ----------
    for tc in range(1, T + 1):
        n = next(it)
        A = [next(it) for _ in range(n)]
        B = [next(it) for _ in range(n)]

        # Condition 1: Impossible if any A[i] > B[i]
        if any(A[i] > B[i] for i in range(n)):
            out_lines.append(f"Case #{tc}: -1")
            continue

        maxv = max(max(A), max(B))
        posA = [[] for _ in range(maxv + 1)]
        need = [[] for _ in range(maxv + 1)]

        # Track where each temperature appears in A and where changes are needed
        for i in range(n):
            posA[A[i]].append(i + 1)
            if A[i] != B[i]:
                need[B[i]].append(i + 1)

        ops = []
        possible = True

        # Process from high to low values
        for v in range(maxv, 0, -1):
            if not need[v]:
                continue
            if not posA[v]:
                possible = False
                break
            src = posA[v][0]
            for idx in need[v]:
                ops.append((src, idx))

        if not possible:
            out_lines.append(f"Case #{tc}: -1")
        else:
            out_lines.append(f"Case #{tc}: {len(ops)}")
            for x, y in ops:
                out_lines.append(f"{x} {y}")

    # ---------- WRITE OUTPUT TO FILE ----------
    with open(output_filename, "w") as outfile:
        outfile.write("\n".join(out_lines))

    print(f"✅ Output written to '{output_filename}' successfully!")


# ---------- MAIN ----------
if __name__ == "__main__":
    solve()
