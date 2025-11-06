# Chapter 3 - Meta Scaling Problem (with file I/O)
# Reads input from "input.txt" and writes output to "output.txt"

import math

def solve():
    input_file = "final1input.txt"
    output_file = "final1output.txt"

    with open(input_file, "r") as f:
        T = int(f.readline().strip())
        results = []

        for case_num in range(1, T + 1):
            N, A, B = map(int, f.readline().split())

            # Find the largest divisor of B that is <= A
            best_div = 1
            for d in range(1, int(math.sqrt(B)) + 1):
                if B % d == 0:
                    if d <= A:
                        best_div = max(best_div, d)
                    if B // d <= A:
                        best_div = max(best_div, B // d)

            # Phase 1: product = best_div (coolness after N days)
            first_half = [1] * (N - 1) + [best_div // (math.prod([1]*(N-1)) or 1)]

            # Phase 2: product = B / best_div
            remaining = B // best_div
            second_half = [1] * (N - 1) + [remaining // (math.prod([1]*(N-1)) or 1)]

            # Combine both halves
            seq = first_half + second_half
            seq_str = " ".join(map(str, seq))

            results.append(f"Case #{case_num}: {seq_str}")

    with open(output_file, "w") as f:
        f.write("\n".join(results))

    print(f"✅ Output written to '{output_file}' successfully!")


if __name__ == "__main__":
    solve()
