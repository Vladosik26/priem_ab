from PIL import Image
import numpy as np


#Функция LSB
def hide_data(image_path,data_bytes, output_path):
    image = Image.open(image_path).convert('RGB') # Получаем изображение и конвертируем в RGB
    image_data = np.array(image)    # Конвертируем изображение в массив
    data_len = len(data_bytes)
    len_bytes = data_len.to_bytes(4, byteorder='big')
    full_data = len_bytes + data_bytes # Объединяем длину и сами данные подписи в один байтовый массив
    bits = np.unpackbits(np.frombuffer(full_data, dtype=np.uint8)) # Переводим байты в массив бит из 0 и 1
    flat_image = image_data.flatten() # Выравниваем картинку в один плоский массив пикселей
    if len(bits) > len(flat_image):
        raise ValueError("Ошибка: Разрешение картинки слишком мало для подписи!")
    flat_image[:len(bits)] = (flat_image[:len(bits)] & 0xFE) | bits # Обнуляем младший бит изображения и заменяем на бит информации
    new_image_data = flat_image.reshape(image_data.shape) #Возвращаем массиву пикселей исходную трехмерную форму
    # Создаем изображение из измененного массива и сохраняем в PNG
    result_image = Image.fromarray(new_image_data.astype(np.uint8))
    result_image.save(output_path, format='PNG')
    print(f"Данные успешно вшиты в {output_path}")

#Функция извлечения LSB
def extract_data(image_path):
    image = Image.open(image_path).convert('RGB')
    image_data = np.array(image) # Конвертируем изображение в массив
    flat_image = image_data.flatten() # Выравниваем картинку в один плоский массив пикселей
    all_bits = flat_image & 1 #Вытаскиваем младший бит из каждого пикселя
    len_bits = all_bits[:32]
    len_bytes = np.packbits(len_bits).tobytes() # Собираем биты в строку байт
    data_len = int.from_bytes(len_bytes, byteorder='big') # Переводим 4 байта обратно в обычное число (int)
    # Извлекаем подпись
    start_index = 32
    end_index = start_index + (data_len * 8)
    data_bits = all_bits[start_index:end_index] # Отрезаем биты, которые принадлежат подписи и переводим в байты
    extracted_bytes = np.packbits(data_bits).tobytes()
    
    return extracted_bytes

