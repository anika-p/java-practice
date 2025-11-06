import sys
from collections import defaultdict
import io

def calculate_feather_cost(N, A):
    """
    Core logic to calculate the sum of costs for all contiguous subarrays.
    Cost = Total Length Sum (S_len) - Penalty Sum (S_D)
    """
    if N == 0:
        return 0

    # 1. Calculate Prefix XORs (P)
    # P_i = A_1 ^ ... ^ A_i. P_0 is always 0.
    P = [0] * (N + 1)
    current_xor = 0
    for i in range(N):
        current_xor ^= A[i]
        P[i + 1] = current_xor
        
    # 2. Count Occurrences (C_v)
    # This counts the frequency (k) of each XOR sum value in P[0...N].
    counts = defaultdict(int)
    for p_val in P:
        counts[p_val] += 1
        
    # 3. Calculate Total Length Sum (S_len)
    # Sum of lengths of all N(N+1)/2 subarrays. Formula: N * (N + 1) * (N + 2) / 6
    S_len = N * (N + 1) * (N + 2) // 6
    
    # 4. Calculate Penalty Sum (S_D)
    # S_D = sum_v [ C(k, 2) + C(k, 3) ], where k=C_v.
    S_D = 0
    
    for count in counts.values():
        k = count
        
        # C(k, 2) and C(k, 3) are the contributions to the penalty sum
        if k >= 2:
            # Term 1: C(k, 2) = k(k-1)/2
            S_D += k * (k - 1) // 2
            
            if k >= 3:
                # Term 2: C(k, 3) = k(k-1)(k-2)/6
                S_D += k * (k - 1) * (k - 2) // 6
                
    # 5. Compute Final Cost
    return S_len - S_D


def process_file(input_filename='narrow_input.txt', output_filename='narrow_output.txt'):
    """
    Handles reading from the input file, processing test cases, and writing to the output file.
    """
    try:
        # Read all lines from the specified file
        with open(input_filename, 'r') as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        print(f"Error: Input file '{input_filename}' not found.")
        return
    except Exception as e:
        print(f"Error reading input file: {e}")
        return

    if not lines:
        return

    # Use a StringIO buffer to simulate reading line-by-line from a clean input stream
    input_stream = io.StringIO('\n'.join(lines))

    # The first line is T, the number of test cases
    try:
        T = int(input_stream.readline())
    except ValueError:
        print("Error: Input file must start with the number of test cases (T).")
        return

    results = []

    for t in range(1, T + 1):
        try:
            # Read N (length of array)
            N = int(input_stream.readline())

            # Read array A
            if N > 0:
                A = list(map(int, input_stream.readline().split()))
            else:
                A = []
        
        except EOFError:
            print(f"Warning: Reached end of file unexpectedly after Case #{t-1}.")
            break
        except Exception as e:
            print(f"Error reading data for Case #{t}: {e}. Skipping.")
            continue

        # Calculate the cost
        total_cost = calculate_feather_cost(N, A)
        
        results.append(f"Case #{t}: {total_cost}")

    # Write the results to the specified output file
    try:
        with open(output_filename, 'w') as f:
            f.write("\n".join(results) + "\n")
        print(f"✅ Successfully processed {t-1} cases. Results written to '{output_filename}'.")
    except Exception as e:
        print(f"Error writing to output file: {e}")

if __name__ == "__main__":
    # Ensure your input file is named 'input.txt' in the same directory.
    process_file(input_filename='narrow_input.txt', output_filename='narrow_output.txt')