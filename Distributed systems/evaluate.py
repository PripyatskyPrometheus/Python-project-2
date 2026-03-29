import numpy as np
import cv2
import skimage.metrics 

def mse(image_1, image_2):
    err = np.sum((image_1.astype("float") - image_2.astype("float")) ** 2) / float(image_1.shape[0] * image_1.shape[1])
    return err

def calculate_metrics(original_image_path, processed_image_path):
    original = cv2.imread(original_image_path)
    processed = cv2.imread(processed_image_path)
    
    if original is None or processed is None:
        raise ValueError("Не удалось загрузить одно из изображений")
    
    if original.shape != processed.shape:
        processed = cv2.resize(processed, (original.shape[1], original.shape[0]))
    
    original_gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
    processed_gray = cv2.cvtColor(processed, cv2.COLOR_BGR2GRAY)
    
    mse_value = mse(original, processed)
    psnr_value = skimage.metrics.peak_signal_noise_ratio(original, processed)
    ssim_value = skimage.metrics.structural_similarity(original_gray, processed_gray)
    
    return {
        'MSE': mse_value,
        'PSNR': psnr_value,
        'SSIM': ssim_value
    }

def print_metrics(original_image_path, noisy_image_path, restored_image_path):
    print("Оценка качества изображений:")
    
    metrics_noisy = calculate_metrics(original_image_path, noisy_image_path)
    print("Зашумленное изображение:")
    print(f"MSE: {metrics_noisy['MSE']}")
    print(f"PSNR: {metrics_noisy['PSNR']} dB")
    print(f"SSIM: {metrics_noisy['SSIM']}\n")
    
    metrics_restored = calculate_metrics(original_image_path, restored_image_path)
    print("Восстановленное изображение:")
    print(f"MSE: {metrics_restored['MSE']}")
    print(f"PSNR: {metrics_restored['PSNR']} dB")
    print(f"SSIM: {metrics_restored['SSIM']}\n")
    
    psnr_improvement = metrics_restored['PSNR'] - metrics_noisy['PSNR']
    ssim_improvement = metrics_restored['SSIM'] - metrics_noisy['SSIM']
    mse_improvement = metrics_noisy['MSE'] - metrics_restored['MSE']
    
    print("Разница после восстановления:")
    print(f"MSE: -{mse_improvement}")
    print(f"PSNR: +{psnr_improvement} dB")
    print(f"SSIM: +{ssim_improvement}")
    
    return metrics_noisy, metrics_restored


#if __name__ == "__main__":
#    image_path = "Distributed systems/image/09_lena2.tif"
#    noisy_image_path = "Distributed systems/image/noisy_image.jpg"
#    restored_image_path = "Distributed systems/image/restored_image.jpg"

#    print_metrics_comparison(image_path, noisy_image_path, restored_image_path)