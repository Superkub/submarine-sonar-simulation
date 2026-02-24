import random
import matplotlib.pyplot as plt

def create_board():
    return [[0, 0, 0], [0, 0, 0]]

def display_board(board):
    for row in board:
        print(row)

def roll_dice():
    return random.randint(1, 6)

def sample_board(rolls_per_round=6):
    board = create_board()
    for _ in range(rolls_per_round):
        r = roll_dice()
        board[(r - 1) // 3][(r - 1) % 3] += 1
    print("Sample board after one round (2x3):")
    display_board(board)

def simulate_average(trials=10_000, rolls_per_round=6):
    results = []
    for _ in range(trials):
        rolls = [roll_dice() for _ in range(rolls_per_round)]
        results.append(len(set(rolls)))
    avg = sum(results) / trials
    print(f"Average number of submarines found: {avg:.3f}")
    return results

def plot_distribution(results):
    counts = [0] * 7
    for k in results:
        counts[k] += 1

    total = len(results)
    print("\nDistribution over trials:")
    for k in range(1, 7):
        pct = 100 * counts[k] / total
        print(f"{k} unique: {counts[k]} of {total} ({pct:.2f}%)")

    plt.bar([1, 2, 3, 4, 5, 6], counts[1:])
    plt.xlabel("Number of submarines found (1..6)")
    plt.ylabel(f"Frequency out of {total}")
    plt.title("Submarine game – simulated distribution")
    plt.show()

if __name__ == "__main__":
    sample_board()
    dist = simulate_average(trials=10_000, rolls_per_round=6)
    plot_distribution(dist)