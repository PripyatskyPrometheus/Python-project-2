from Tree import Tree

import matplotlib.pyplot as plt

def main():
    m, N, stop_signal = 5, 100, 'A'
    
    tree = Tree(m, N, stop_signal)
    nodes, finale, alpha_list, nodes_list = tree.generate_tree_with_convergence()

    final_alpha = tree.alpha(nodes, finale)
    print(f"Итоговое α: {final_alpha}")

    plt.figure(figsize=(10, 4))
    plt.plot(nodes_list, alpha_list, 'blue')
    plt.xlabel('Число узлов P')
    plt.ylabel('α(P)')
    plt.title('Сходимость параметра α')
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()