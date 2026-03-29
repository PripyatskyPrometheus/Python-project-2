import random
import matplotlib.pyplot as plt

class Tree:
    def __init__(self, m, N, stop_signal):
        self.m = m
        self.N = N
        self.stop_signal = stop_signal
        self.histogram = [0] * m
    
    def generate_random_tree(self): # для 2 и 4 заданий
        nodes = []
        finale_nodes = []
        level = [1]
        name_node = 1
        nodes.append((name_node, 0))

        while len(nodes) < self.N and level:
            next_level = []
            prev_level = []

            for parent_name in level:
                if len(nodes) >= self.N:
                    break

                count_children_nodes = random.randint(0, self.m - 1)
                self.histogram[count_children_nodes] += 1

                for j in range(count_children_nodes):
                    if len(nodes) >= self.N:
                        break
                    name_node += 1
                    nodes.append((name_node, parent_name))
                    next_level.append(name_node)

                if count_children_nodes == 0:
                    finale_nodes.append(parent_name)
                    
            prev_level = level
            level = next_level

        if self.stop_signal == "A":
            for node in level:
                if node not in finale_nodes:
                    finale_nodes.append(node)

            for parent_name in prev_level:
                has_children = False
                for node, parent in nodes:
                    if parent == parent_name:
                        has_children = True
                if not has_children and parent_name not in finale_nodes:
                    finale_nodes.append(parent_name)
        
        return nodes, finale_nodes
    
    def generate_deterministic_tree(self): # для 3 задания
        nodes = []
        finale_nodes = []
        level = [1]
        name_node = 1
        nodes.append((name_node, 0))

        while len(nodes) < self.N and level:
            next_level = []
            prev_level = []

            for parent_name in level:
                if len(nodes) >= self.N:
                    break

                count_children_nodes = self.m - 1

                for j in range(count_children_nodes):
                    if len(nodes) >= self.N:
                        break
                    name_node += 1
                    nodes.append((name_node, parent_name))
                    next_level.append(name_node)

                created_children = min(count_children_nodes, self.N - len(nodes))
                if created_children == 0:
                    finale_nodes.append(parent_name)
            
            prev_level = level
            level = next_level

        if self.stop_signal == "A":
            for node in level:
                if node not in finale_nodes:
                    finale_nodes.append(node)

            for parent_name in prev_level:
                has_children = False
                for node, parent in nodes:
                    if parent == parent_name:
                        has_children = True
                if not has_children and parent_name not in finale_nodes:
                    finale_nodes.append(parent_name)

        return nodes, finale_nodes

    def generate_tree_with_convergence(self): # для 5 задания
        nodes = []
        finale_nodes = [1]
        level = [1]
        name_node = 1
        nodes.append((name_node, 0))

        alpha_list = [1.0]
        nodes_list = [1]

        while len(nodes) < self.N and level:
            next_level = []
            prev_level = []

            for parent_name in level:
                if len(nodes) >= self.N:
                    break
                
                count_children = random.randint(0, self.m - 1)
                if count_children > 0 and parent_name in finale_nodes:
                    finale_nodes.remove(parent_name)
                
                for j in range(count_children):
                    if len(nodes) >= self.N:
                        break
                    
                    name_node += 1
                    nodes.append((name_node, parent_name))
                    next_level.append(name_node)
                    
                    finale_nodes.append(name_node)
                    
                    current_alpha = self.alpha(nodes, finale_nodes)
                    alpha_list.append(current_alpha)
                    nodes_list.append(len(nodes))
                    
                    if len(nodes) == 20:
                        print("Графический фрагмент из первых 20 узлов:")
                        self.print_tables(nodes, finale_nodes)
                
                if count_children == 0 and parent_name not in finale_nodes:
                    finale_nodes.append(parent_name)
                    
                    current_alpha = self.alpha(nodes, finale_nodes)
                    alpha_list.append(current_alpha)
                    nodes_list.append(len(nodes))

            prev_level = level
            level = next_level

        if self.stop_signal == "A":
            for node in level:
                if node not in finale_nodes:
                    finale_nodes.append(node)

            for parent_name in prev_level:
                has_children = False
                for node, parent in nodes:
                    if parent == parent_name:
                        has_children = True
                if not has_children and parent_name not in finale_nodes:
                    finale_nodes.append(parent_name)

        current_alpha = self.alpha(nodes, finale_nodes)
        alpha_list.append(current_alpha)
        nodes_list.append(len(nodes))

        print("Проверка:")
        print(f"Всего узлов: {len(nodes)}")
        print(f"Висячих узлов: {len(finale_nodes)}")
        print(f"α должен быть: {current_alpha}")
        #print(f"α должен быть: {self.alpha(nodes, finale_nodes)}")
        
        return nodes, finale_nodes, alpha_list, nodes_list
    
    def alpha(self, nodes, finale_nodes):
        if finale_nodes: 
            return len(nodes) / len(finale_nodes) 
        else:
            return 0
    
    def create_histogram(self):
        plt.figure(figsize=(10, 8))
        values = list(range(self.m))
        plt.bar(values, self.histogram, color='blue')
        plt.xlabel('Число исходящих рёбер')
        plt.ylabel('Количество узлов')
        plt.title(f'Гистограмма числа исходящих рёбер (m={self.m})')
        plt.xticks(values)
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    def validate_histogram(self):
        total_count_nodes = sum(self.histogram)
    
        theoretical_mean = (self.m - 1) / 2
        actual_mean = 0
        for i, count in enumerate(self.histogram):
            actual_mean += i * count
        
        actual_mean = actual_mean / total_count_nodes
        
        print(f"Ожидаемое среднее значение: {theoretical_mean}")
        print(f"Фактическое среднее значение: {actual_mean}")
        
        if abs(actual_mean - theoretical_mean) < 1.0:
            print("Гистограмма прошла проверку")
        else:
            print("Гистограмма не прошла проверку\n")


    def print_tables(self, nodes, finale_nodes):
        print("Уровень 1:", end=" ")
        level_tree = 1
        
        for node_name, parent_name in nodes:
            level = 1
            tmp_name = parent_name
            while tmp_name != 0:
                level += 1
                tmp_name = next((p for n, p in nodes if n == tmp_name), 0)

            if level > level_tree:
                print(f"\nУровень {level}:", end=" ")
                level_tree = level

            print(f"{node_name}-{parent_name}", end=" ")
        
        print("\nТаблица висячих вершин:")
        print(" ".join(map(str, sorted(finale_nodes))))
        print("\n")

    def validate_alpha(self, alpha_random, alpha_deterministic):
        print("Проверка:")
        print(f"α случайного дерева: {alpha_random}")
        print(f"α детерминированного дерева: {alpha_deterministic}")

        theoretical_alpha = (self.m - 1) / (self.m - 2)
        
        print(f"Теоретическое α детерминированного дерева: {theoretical_alpha}")
        
        if alpha_random > alpha_deterministic:
            print("Утверждение верно: α_случайного > α_детерминированного")
        else:
            print("Ошибка! Утверждение не верно!\n")

    def height_tree(self, nodes):
        max_level = 1
        for node_name, parent_name in nodes:
            level = 1
            tmp_name = parent_name
            while tmp_name != 0:
                level += 1
                tmp_name = next((p for n, p in nodes if n == tmp_name), 0)
            max_level = max(max_level, level)
        return max_level