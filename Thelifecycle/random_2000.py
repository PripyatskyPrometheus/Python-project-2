import statistics as sts
from Tree import Tree

def main():
    m = 5
    N = 100
    R = 2000
    stop_rule = 'A'
    
    tree = Tree(m, N, stop_rule)
    
    alphas = []
    heights = []
    total_nodes_list = []
    finale_nodes_list = []
    
    print(f"Генерация {R} случайных деревьев\n")
    
    with open("table_2000_random_trees.txt", 'w', encoding='utf-8') as f:
        f.write("Номер|Узлы|Висячие|Высота|α|Статус\n")
        f.write("-" * 50 + "\n")
        
        for i in range(R):
            nodes, finale_nodes = tree.generate_random_tree()
            
            status = "OK"
            if len(nodes) < 10:
                status = "Слишком мало узлов"
            elif len(finale_nodes) == 0:
                status = "Нет висячих узлов"
            
            f.write(f"{i+1:4} | {len(nodes):4} | {len(finale_nodes):7} | {tree.height_tree(nodes):6} | {tree.alpha(nodes, finale_nodes):.4f} | {status}\n")
            
            if status == "OK":
                alphas.append(tree.alpha(nodes, finale_nodes))
                heights.append(tree.height_tree(nodes))
                total_nodes_list.append(len(nodes))
                finale_nodes_list.append(len(finale_nodes))
    
    print(f"Успешно сгенерировано {len(alphas)} деревьев из {R}\n")
    
    if alphas:
        mean_alpha = sts.mean(alphas)
        variance_alpha = sts.variance(alphas)
        stdev_alpha = sts.stdev(alphas)
        mean_finale = sts.mean(finale_nodes_list)

        print("Статистические результаты:")
        print(f"Среднее значение α: {mean_alpha:.4f}")
        print(f"Дисперсия α: {variance_alpha:.4f}")
        print(f"СКО α: {stdev_alpha:.4f}")
        print(f"Среднее число висячих вершин: {mean_finale:.2f}")
        print(f"Средняя высота дерева: {sts.mean(heights):.2f}\n")

if __name__ == "__main__":
    main()