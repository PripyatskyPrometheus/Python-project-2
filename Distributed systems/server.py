import socket
import cv2
from evaluate import print_metrics
import scipy.ndimage

def restore_image(noisy_image):
    return scipy.ndimage.median_filter(noisy_image, 3)

def start_server(original_image_path, noisy_image_path, restored_image_path):
    host = '127.0.0.1'
    port = 12345

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen(1)
        print(f"Сервер запущен, на {host}:{port}.\nОжидание подключения...")
        conn, addr = s.accept()

        with conn:
            print(f"Подключился клиент {addr}")

            data = b''
            while True:
                packet = conn.recv(4096)
                if not packet:
                    break
                data += packet

            with open(noisy_image_path, 'wb') as f:
                f.write(data)

            noisy_image = cv2.imread(noisy_image_path)
            restored_image = restore_image(noisy_image)
            cv2.imwrite(restored_image_path, restored_image)

            print("Изображение обработано и сохранено")

            print_metrics(original_image_path, noisy_image_path, restored_image_path)

if __name__ == "__main__":
    image_path = "Distributed systems/image/09_lena2.tif"
    noisy_image = "Distributed systems/image/noisy_image.jpg"
    restored_image = "Distributed systems/image/restored_image.jpg"

    start_server(image_path, noisy_image, restored_image)