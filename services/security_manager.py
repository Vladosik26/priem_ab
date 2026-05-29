from ecc_handler import get_keys, create_signature, verify_signature
from lsb_stego import hide_data, extract_data

# Функция защиты данных (регистрация)
def protect_user_data(user_info, input_image_path, output_image_path):
    data_bytes = user_info.encode('utf-8') # Переводим в байты
    private_key_bytes, public_key_bytes = get_keys() 
    signature_bytes = create_signature(private_key_bytes, data_bytes)
    hide_data(input_image_path, signature_bytes, output_image_path)
    return private_key_bytes, public_key_bytes

# Функция верификации
def verify_user_data(image_path, public_key_bytes, expected_user_info):
    extracted_signature = extract_data(image_path) # Извлекаем подпись
    data_bytes = expected_user_info.encode('utf-8') # Готовим данные для сравнения
    return verify_signature(public_key_bytes, extracted_signature, data_bytes)