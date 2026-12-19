'''
Lock the folder
'''
import os
import shutil
import pyzipper

def lock_folder(folder_path, password):
    folder_path = os.path.normpath(folder_path)
    zip_path = folder_path + ".zip"
    
    # Use ZIP_DEFLATED for fast compression (or ZIP_STORED for instant locking)
    with pyzipper.AESZipFile(zip_path, 'w', compression=pyzipper.ZIP_DEFLATED, encryption=pyzipper.WZ_AES) as zf:
        zf.setpassword(password.encode('utf-8'))
        
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, os.path.dirname(folder_path))
                print(f"Encrypting: {file}...")  # Shows live progress
                zf.write(file_path, arcname)
                
    shutil.rmtree(folder_path)
    print(f"Folder locked successfully into: {zip_path}")

target_folder = r"C:\Users\MSI\Downloads\18-12-2026"
secret_password = ""

if os.path.exists(target_folder):
    lock_folder(target_folder, secret_password)
else:
    print("Folder not found.")

'''
Unlock the folder
'''
import subprocess
import sys

try:
    import pyzipper
except ModuleNotFoundError:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyzipper'])
    import pyzipper

zip_path = r'C:\Users\MSI\Downloads\18-12-2026.zip'
extract_to = r'C:\Users\MSI\Downloads'
password = 'my_p@sW0rd'

with pyzipper.AESZipFile(zip_path, 'r') as zf:
    zf.setpassword(password.encode('utf-8'))
    zf.extractall(path=extract_to)

print("File unlocked and extracted successfully!")

