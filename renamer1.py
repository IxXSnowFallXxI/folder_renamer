import random
import string
import os
folder_name_lenth = input("Введите диапазон количества символов в папке цифрами через запятую: ").split(",")
quantity_of_folder = int(input("Введите количествo папок которое вы хотите создать: "))
base_path = input("Введите путь к папке: ").strip()
def folder_maker():
    letters = string.ascii_letters
    a, b = folder_name_lenth
    for _ in range(quantity_of_folder):
        folder_name = ("".join(random.sample(letters, random.randint(int(a), int(b)))))
        folder_name += "".join(str(random.randint(0, 9)) for _ in range(random.randint(1, 4)))
        full_path = os.path.join(base_path, folder_name)
        file =  os.makedirs(full_path, exist_ok=True)               
folder_maker()
