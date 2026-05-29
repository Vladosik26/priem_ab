from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature

### Функция генерация ключей
def get_keys():
    private_key = ec.generate_private_key(ec.SECP256R1())   # 1. Генерация закрытого ключа на основе кривой SECP256R1
    public_key = private_key.public_key()   # 2. На основе закрытого ключа получаем открытый 
    public_key_bytes = public_key.public_bytes( # 3. Перевод публичного ключа в байты (PEM)
        encoding=serialization.Encoding.PEM, # Текстовый формат Base64 с заголовками
        format=serialization.PublicFormat.SubjectPublicKeyInfo # Стандарт описания публичного ключа
    )
    private_key_bytes = private_key.private_bytes( #  Перевод закрытого ключа в байты (PEM)
        encoding=serialization.Encoding.PEM, # Текстовый формат Base64 с заголовками
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption() # Закрытый ключ храним без шифрования
    )
    return private_key_bytes, public_key_bytes 

### Функция создание подписи
def create_signature(private_key_bytes,data_bytes):
    private_key = serialization.load_pem_private_key(private_key_bytes, password=None)
    signature = private_key.sign(data_bytes, ec.ECDSA(hashes.SHA256()))
    return signature

### Функция проверки подписи
def verify_signature(public_key_bytes, signature, data_bytes):
    public_key = serialization.load_pem_public_key(public_key_bytes)    # Восстанавливаем открытый ключ из байтов
    try: 
        public_key.verify(signature,data_bytes,ec.ECDSA(hashes.SHA256()))   # Проверяем подпись, передаём подпись, байты данных и алгоритм
    except InvalidSignature:
        return False  # возвращаем Ложь 
    else:
        return True   # Подпись верна — возвращаем Истину
