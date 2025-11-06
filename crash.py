import sys

def solve():
    """
    Reads the number of test cases and corresponding dish strings from standard input,
    determines the winner for each case, and returns the formatted results.
    """
    try:
        # Read the number of test cases
        T = int(sys.stdin.readline().strip())
    except:
        # Handle case where input might be empty or formatted incorrectly
        return "" 
        
    results = []
    
    for t in range(1, T + 1):
        # Read N (length of the string)
        try:
            N = int(sys.stdin.readline().strip())
        except:
            # Handle potential EOF or bad format
            N = 0
            
        # Read the dish string S
        S = sys.stdin.readline().strip()
        
        # 1. Find indices of all 'A's and 'B's
        # Store 0-indexed positions
        A_indices = [i for i, char in enumerate(S) if char == 'A']
        B_indices = [i for i, char in enumerate(S) if char == 'B']
        
        N_A = len(A_indices)
        N_B = len(B_indices)
        N_min = min(N_A, N_B)
        
        # B_prime_indices: Indices of B's from right to left (for B'_k)
        B_prime_indices = B_indices[::-1] 
        
        alice_wins = False
        
        # 2. Check for an early advantage (k*): A_k > B'_k
        # We iterate for k from 0 to N_min - 1 (which corresponds to 1st to N_min-th critical dish)
        for k in range(N_min):
            # A_indices[k] is the index of the (k+1)-th 'A'
            A_k = A_indices[k]
            # B_prime_indices[k] is the index of the (k+1)-th 'B' from the right
            B_k_prime = B_prime_indices[k]
            
            # If the k-th 'A' is to the right of the k-th 'B' from the right, Alice wins decisively
            if A_k > B_k_prime:
                alice_wins = True
                break
        
        # 3. Check the total count (if no early advantage)
        if not alice_wins:
            if N_A > N_B:
                # If N_A > N_B and no positional disadvantage, Alice wins on count
                alice_wins = True
            else:
                # Bob wins if N_A <= N_B (either on count or because the last move is his)
                alice_wins = False
                
        winner = "Alice" if alice_wins else "Bob"
        results.append(f"Case #{t}: {winner}")
        
    return "\n".join(results)

def main():
    """
    Sets up file redirection for input/output and prints the final result.
    """
    
    # --- File Redirection Setup ---
    # Replace 'input.txt' and 'output.txt' with your desired filenames
    input_file_name = 'crash_input.txt'
    output_file_name = 'crash_output.txt'
    
    try:
        # Redirect standard input to read from the input file
        sys.stdin = open(input_file_name, 'r')
    except FileNotFoundError:
        print(f"Error: Input file '{input_file_name}' not found.")
        return

    # Call the core logic
    output_content = solve()

    # --- Output Writing ---
    try:
        # Write the results to the output file
        with open(output_file_name, 'w') as f:
            f.write(output_content + "\n")
        print(f"Successfully processed. Results written to '{output_file_name}'.")
    except Exception as e:
        print(f"Error writing to output file: {e}")

if __name__ == "__main__":
    main()