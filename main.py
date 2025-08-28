import os
import shutil
import time
import schedule

def oraganize_folder(folder_path):
    file_types={
        'Images':['.jpg','.jpeg','.png'],
        'Documents':['.pdf','.txt','.docx','.xlsx'],
        'Videos':['.mp4'],
        'Audio':['.mp3'],
        'Archives':['.zip'],
        'Scripts':['.py','.ps']
    }

    for filename in os.listdir(folder_path):              #checking in the folder_path directory
        file_path=os.path.join(folder_path,filename)      #setting the path to the filename so we can modify the path
        if os.path.isfile(file_path):                      #checking if it is a file or folder
            name,ext = os.path.splitext(filename)          #splitting the ex:hello.txt into hello and .txt
            for folder,extension in file_types.items():
                if ext in extension:
                    target_folder = os.path.join(folder_path,folder)              #setting the path for sub folders
                    os.makedirs(target_folder,exist_ok=True)                      #creating the subfolder in the above path
                    shutil.move(file_path,os.path.join(target_folder,filename))   #moving the files to sub folders
                    print(f"{filename} is organized into {folder}")
    


        

if __name__ =="__main__":
    oraganize_folder("C:\Projects\FileHandler")
