from Tree import Tree

def main():
    m = 5
    N = 100
    stop_signal = 'A'
    print(f"Параметры: m={m}, N={N}, правило остановки: {stop_signal}\n")
    
    tree = Tree(m, N, stop_signal)
    
    print("1. Случайное дерево:")
    random_nodes, random_finale = tree.generate_random_tree()
    random_alpha = tree.alpha(random_nodes, random_finale)
    
    tree.print_tables(random_nodes, random_finale)
    print(f"α случайного дерева = {random_alpha:}\n")
    
    print("2. Детерминированное дерево:")
    det_nodes, det_hanging = tree.generate_deterministic_tree()
    det_alpha = tree.alpha(det_nodes, det_hanging)
    
    tree.print_tables(det_nodes, det_hanging)
    print(f"α детерминированного дерева = {det_alpha:}")
    print(f"Всего узлов: {len(det_nodes)}, Висячих: {len(det_hanging)}\n")

    tree.validate_alpha(random_alpha, det_alpha)

if __name__ == "__main__":
    main()