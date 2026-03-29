from Tree import Tree

def main():
    m = 5
    N = 100
    stop_signal = 'A'
    
    print(f"Параметры: m={m}, N={N}, правило остановки: {stop_signal}\n")
    
    tree = Tree(m, N, stop_signal)

    nodes, finale_nodes = tree.generate_random_tree()

    tree.print_tables(nodes, finale_nodes)
    
    alpha = tree.alpha(nodes, finale_nodes)
    print(f"Структурный параметр α:")
    print(f"Всего узлов: {len(nodes)}")
    print(f"Висячих узлов: {len(finale_nodes)}")
    print(f"α = {alpha}\n")

    print("Гистограмма:")
    for i in range(m):
        print(f"Число узлов с {i} потомками: {tree.histogram[i]}")
    print("\n")

    tree.validate_histogram()

    tree.create_histogram()
    
if __name__ == "__main__":
    main()