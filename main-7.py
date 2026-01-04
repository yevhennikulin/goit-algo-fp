import random
import matplotlib.pyplot as plt


def monte_carlo_dice(num_simulations):
    results = {i: 0 for i in range(2, 13)}
    
    for _ in range(num_simulations):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total = dice1 + dice2
        results[total] += 1
    
    probabilities = {k: (v / num_simulations) * 100 for k, v in results.items()}
    return probabilities


def analytical_probabilities():
    probabilities = {
        2: 1/36 * 100,
        3: 2/36 * 100,
        4: 3/36 * 100,
        5: 4/36 * 100,
        6: 5/36 * 100,
        7: 6/36 * 100,
        8: 5/36 * 100,
        9: 4/36 * 100,
        10: 3/36 * 100,
        11: 2/36 * 100,
        12: 1/36 * 100
    }
    return probabilities


if __name__ == "__main__":
    num_simulations = 1000000
    
    print(f"Симуляція {num_simulations} кидків двох кубиків\n")
    
    monte_carlo = monte_carlo_dice(num_simulations)
    analytical = analytical_probabilities()
    
    print("Сума | Монте-Карло | Аналітична | Різниця")
    print("-" * 50)
    for sum_value in range(2, 13):
        mc_prob = monte_carlo[sum_value]
        an_prob = analytical[sum_value]
        diff = abs(mc_prob - an_prob)
        print(f"{sum_value:4} | {mc_prob:10.2f}% | {an_prob:9.2f}% | {diff:6.2f}%")
    
    sums = list(range(2, 13))
    mc_probs = [monte_carlo[s] for s in sums]
    an_probs = [analytical[s] for s in sums]
    
    x = range(len(sums))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar([i - width/2 for i in x], mc_probs, width, label='Монте-Карло', alpha=0.8)
    ax.bar([i + width/2 for i in x], an_probs, width, label='Аналітична', alpha=0.8)
    
    ax.set_xlabel('Сума')
    ax.set_ylabel('Ймовірність (%)')
    ax.set_title('Порівняння ймовірностей: Монте-Карло vs Аналітичний розрахунок')
    ax.set_xticks(x)
    ax.set_xticklabels(sums)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.show()

