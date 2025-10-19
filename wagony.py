import sys
from math import inf


def solve_train_problem(n, d, a, b):


    # Koszt połączenia
    def f(i, j):
        return (a * i + b * j) % 1001

    memo = {}

    # Rozwiązanie
    def solve(x):
        if x in memo:
            return memo[x]

        if x == 1:
            return 0

        if x == 2:
            return f(1, 1)

        min_cost = inf
        left = max(1, (x - d) // 2)
        right = min(x, ((x + d) // 2) + 1)

        for i in range(left, right):
            j = x - i
            current_cost = solve(i) + solve(j) + f(i, j)
            min_cost = min(min_cost, current_cost)

        memo[x] = min_cost
        return min_cost

    return solve(n)

def process_file(input_file, output_file):
    try:
        with open(input_file, 'r') as f:
            line=f.readline()
            (n, d, a, b) = map(int, line.split())

        result = solve_train_problem(n, d, a, b)

        with open(output_file, 'w', encoding='utf-8') as f_out:
            f_out.write(f"{n}\n"
                        f"{d}\n"
                        f"{a}\n"
                        f"{b}\n"
                        f"{result}\n")
        print(f"Przetworzono plik: {input_file} -> wynik zapisany w {output_file}")

    except Exception as e:
        print(f"Błąd przetwarzania pliku {input_file}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Użycie: python wagony.py <plik_wejściowy> <plik_wyjściowy>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    process_file(input_file, output_file)
