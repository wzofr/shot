from core.director import Director

import os

if __name__ == '__main__':
    os.system('cls')
    
    print("--- SHOT MONITOR STARTING ---")
    
    folder_name = input("Enter the name of the folder to save the screenshots: ")
    
    # Validamos que el usuario no lo deje vacío
    if not folder_name.strip():
        print("Folder name cannot be empty. Using 'default_subject' instead.")
        folder_name = "default_subject"
        
    print(f"\nStarting monitor... \n")
    
    director = Director(folder_name)
    
    director.exe()
