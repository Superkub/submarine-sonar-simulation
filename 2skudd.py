import random
import matplotlib.pyplot as plt


def create_board():
    return [[0, 0, 0],
            [0, 0, 0]]


def display_board(board):
    for row in board:
        print(row)


def roll_dice():
    return random.randint(1, 6)


def index_from_face(face):
    return (face - 1) // 3, (face - 1) % 3


def show_one_sample_board(rolls_per_round=6, shots_per_round=2):
    total_rolls = rolls_per_round * shots_per_round
    board = create_board()
    for _ in range(total_rolls):
        face = roll_dice()
        r, c = index_from_face(face)
        board[r][c] += 1
    print(f"Sample board after one round (2x3), {total_rolls} rolls:")
    display_board(board)


def average_unique(trials=1000, rolls_per_round=6, shots_per_round=2):
    total_rolls = rolls_per_round * shots_per_round
    results = []
    for _ in range(trials):
        rolls = [roll_dice() for _ in range(total_rolls)]
        results.append(len(set(rolls)))
    avg = sum(results) / len(results)
    print(f"Average number of submarines detected per round: {avg:.3f}")
    print(f"(Rolls per round: {total_rolls})")
    return results


def plot_distribution(results, title_suffix="(two shots per round)"):
    counts = [0] * 7
    for k in results:
        counts[k] += 1

    total = len(results)
    for k in range(1, 7):
        pct = 100 * counts[k] / total
        print(f"{k} unique: {counts[k]} out of {total} ({pct:.2f}%)")

    plt.bar([1, 2, 3, 4, 5, 6], counts[1:])
    plt.xlabel("Number of unique submarines detected (1..6)")
    plt.ylabel(f"Frequency out of {total} rounds")
    plt.title(f"Submarine game – simulated distribution {title_suffix}")
    plt.show()


if __name__ == "__main__":
    show_one_sample_board(rolls_per_round=6, shots_per_round=2)
    res = average_unique(trials=10000, rolls_per_round=6, shots_per_round=2)
    plot_distribution(res, title_suffix="(two shots per round)")