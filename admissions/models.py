from django.db import models

class Student(models.Model):
    # Поля для текстовых данных абитуриента
    full_name = models.CharField(max_length=200)
    passport_info = models.CharField(max_length=50)
    # Поле для загрузки фото 
    photo = models.ImageField(upload_to='student_photos/')
    # Поле для публичного ключа 
    public_key = models.TextField()

    def __str__(self):
        return self.full_name

