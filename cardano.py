import random
import sys

def generate_cardano_grid(size=8):
    grid = [[0 for _ in range(size)] for _ in range(size)]
    used = set()

    while len(used) < size * size:
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        if (i, j) in used:
            continue

        rot90 = (j, size - 1 - i)
        rot180 = (size - 1 - i, size - 1 - j)
        rot270 = (size - 1 - j, i)

        if any(pos in used for pos in [rot90, rot180, rot270]):
            continue

        used.update([(i, j), rot90, rot180, rot270])
        grid[i][j] = 1

        if sum(sum(row) for row in grid) == (size * size) // 4:
            break

    return grid

def write_grid_to_file(grid, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        for row in grid:
            line = ''.join(str(x) for x in row)
            f.write(line + '\n')

def read_grid_from_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        grid = []
        for line in f:
            line = line.strip()
            if line:
                row = [int(c) for c in line]
                grid.append(row)
    return grid

def rotate_grid(grid):
    size = len(grid)
    return [[grid[size - j - 1][i] for j in range(size)] for i in range(size)]

def print_grid(grid):
    for row in grid:
        print(" ".join(str(x) for x in row))
    print('\n')

def encrypt_cardano(text, grid):
    size = len(grid)
    grid_copy = [row[:] for row in grid]
    matrix = [[" " for _ in range(size)] for _ in range(size)]
    text = text.replace("\n", " ")

    total_holes = sum(sum(row) for row in grid) * 4
    if len(text) < total_holes:
        text += ' ' * (total_holes - len(text))

    index = 0
    for _ in range(4):
        for i in range(size):
            for j in range(size):
                if grid_copy[i][j] == 1 and index < len(text):
                    matrix[i][j] = text[index]
                    index += 1
        grid_copy = rotate_grid(grid_copy)
    
    return matrix

def decrypt_cardano(encrypted_matrix, grid):
    size = len(grid)
    grid_copy = [row[:] for row in grid]

    decrypted = []
    for _ in range(4):
        for i in range(size):
            for j in range(size):
                if grid_copy[i][j] == 1:
                    decrypted.append(encrypted_matrix[i][j])
        grid_copy = rotate_grid(grid_copy)
    
    result = "".join(decrypted).strip()
    
    return result


def read_text_from_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()

def write_matrix_to_file(filename, matrix):
    with open(filename, "w", encoding="utf-8") as f:
        for row in matrix:
            line = "".join(row)
            f.write(line + "\n")

def read_matrix_from_file(filename, size=8):
    with open(filename, "r", encoding="utf-8") as f:
        matrix = []
        for i, line in enumerate(f):
            if i >= size:
                break
            line = line.rstrip('\n\r')
            if len(line) < size:
                line += ' ' * (size - len(line))
            else:
                line = line[:size]
            matrix.append(list(line))

        while len(matrix) < size:
            matrix.append([' '] * size)

        return matrix

def main():
    if len(sys.argv) < 2:
        print("Используйте команды:")
        print("Создание решётки: python cardano.py generate key.txt")
        print("Шифрование: python cardano.py encrypt input.txt key.txt encrypted.txt")
        print("Дешифрование: python cardano.py decrypt encrypted.txt key.txt decrypted.txt")
        return

    command = sys.argv[1]

    if command == "generate":
        if len(sys.argv) < 3:
            print("Укажите файл для сохранения решётки: python cardano.py generate key.txt")
            return
        
        key_file = sys.argv[2]
        grid = generate_cardano_grid()
        write_grid_to_file(grid, key_file)
        print(f"Решётка сохранена в файл: {key_file}")
        print("Сгенерированная решётка:")
        print_grid(grid)

    elif command == "encrypt":
        if len(sys.argv) < 5:
            print("Использование: python cardano.py encrypt input.txt key.txt encrypted.txt")
            return
        
        input_file = sys.argv[2]
        key_file = sys.argv[3]
        output_file = sys.argv[4]

        grid = read_grid_from_file(key_file)
        text = read_text_from_file(input_file)

        print("Исходный текст:")
        print(text)
        print(f"\nДлина текста: {len(text)} символов")

        encrypted_matrix = encrypt_cardano(text, grid)
        
        write_matrix_to_file(output_file, encrypted_matrix)
        
        print(f"\nЗашифрованный текст сохранен в: {output_file}")
        print("Зашифрованная матрица:")
        for row in encrypted_matrix:
            print(''.join(row))

    elif command == "decrypt":
        if len(sys.argv) < 5:
            print("Использование: python cardano.py decrypt encrypted.txt key.txt decrypted.txt")
            return

        input_file = sys.argv[2]
        key_file = sys.argv[3]
        output_file = sys.argv[4]

        grid = read_grid_from_file(key_file)
        encrypted_matrix = read_matrix_from_file(input_file)

        print("Зашифрованная матрица:")
        for row in encrypted_matrix:
            print(''.join(row))

        decrypted_text = decrypt_cardano(encrypted_matrix, grid)
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(decrypted_text)
        
        print(f"\nРасшифрованный текст сохранен в: {output_file}")
        print("Расшифрованный текст:")
        print(decrypted_text)

    else:
        print("Неизвестная команда. Используйте: generate, encrypt или decrypt")

if __name__ == "__main__":
    main()