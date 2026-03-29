import socket
import cv2
import numpy as np

def impulse_noise(image_original, salt_prob=0.01, pepper_prob=0.01):
    noisy_image = image_original

    num_salt = np.ceil(salt_prob * image_original.size)
    coordinates = [np.random.randint(0, i - 1, int(num_salt)) for i in image_original.shape]
    noisy_image[coordinates[0], coordinates[1], :] = 255

    num_pepper = np.ceil(pepper_prob * image_original.size)
    coordinates = [np.random.randint(0, i - 1, int(num_pepper)) for i in image_original.shape]
    noisy_image[coordinates[0], coordinates[1], :] = 0

    return noisy_image

def client(image_path, host, port):
    image = cv2.imread(image_path)
    if image is None:
        print("Ошибка: изображение не найдено!")
        return

    noisy_image = impulse_noise(image)

    flag, encoded_image = cv2.imencode('.png', noisy_image)
    image_bytes = encoded_image.tobytes()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        print("Соединение с сервером установлено.")

        s.sendall(image_bytes)
        print("Изображение отправлено.")


if __name__ == "__main__":
    image_path = "Distributed systems/image/09_lena2.tif"
    host = "127.0.0.1"
    port = 12345
    client(image_path, host, port)