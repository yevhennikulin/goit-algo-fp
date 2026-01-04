def greedy_algorithm(items, budget):
    ratios = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        ratios.append((name, data["cost"], data["calories"], ratio))
    
    ratios.sort(key=lambda x: x[3], reverse=True)
    
    total_cost = 0
    total_calories = 0
    selected_items = []
    
    for name, cost, calories, ratio in ratios:
        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories
    
    return selected_items, total_calories


def dynamic_programming(items, budget):
    item_list = [(name, data["cost"], data["calories"]) for name, data in items.items()]
    n = len(item_list)
    
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        name, cost, calories = item_list[i - 1]
        for w in range(budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - cost] + calories)
            else:
                dp[i][w] = dp[i - 1][w]
    
    selected_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name, cost, calories = item_list[i - 1]
            selected_items.append(name)
            w -= cost
    
    total_calories = dp[n][budget]
    return selected_items, total_calories


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }
    
    budget = 100
    
    print(f"Бюджет: {budget}")
    print("\nЖадібний алгоритм:")
    greedy_items, greedy_calories = greedy_algorithm(items, budget)
    print(f"Вибрані страви: {greedy_items}")
    print(f"Загальна калорійність: {greedy_calories}")
    
    print("\nДинамічне програмування:")
    dp_items, dp_calories = dynamic_programming(items, budget)
    print(f"Вибрані страви: {dp_items}")
    print(f"Загальна калорійність: {dp_calories}")

