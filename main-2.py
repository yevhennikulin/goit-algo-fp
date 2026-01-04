import matplotlib.pyplot as plt
import numpy as np


def draw_pythagoras_tree(ax, x, y, angle, length, level):
    if level == 0:
        return
    
    x_end = x + length * np.cos(angle)
    y_end = y + length * np.sin(angle)
    
    ax.plot([x, x_end], [y, y_end], 'brown', linewidth=level)
    
    new_length = length * 0.7
    angle_offset = np.pi / 4
    
    draw_pythagoras_tree(ax, x_end, y_end, angle + angle_offset, new_length, level - 1)
    draw_pythagoras_tree(ax, x_end, y_end, angle - angle_offset, new_length, level - 1)


def main():
    level = int(input("Введіть рівень рекурсії (рекомендовано 5-10): "))
    
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Дерево Піфагора - рівень {level}', fontsize=14)
    
    draw_pythagoras_tree(ax, 0, 0, np.pi/2, 2, level)
    
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
