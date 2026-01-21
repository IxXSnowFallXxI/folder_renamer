import os
folder_location = input("Введите расположение папок: ")
folders_new_name = input("Введите новое имя для папок: ")
cnt = 0
os.chdir(folder_location)
all_folders = os.listdir()
def folders_renamer():
    global cnt
    for folder in all_folders:
        new_name = folders_new_name + "_" + str(cnt)
        folder_full_path = os.path.join(folder_location, folder)
        os.rename(folder_full_path, os.path.join(folder_location, new_name))
        cnt += 1
folders_renamer()
                  
        
    
