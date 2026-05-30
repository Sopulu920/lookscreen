import random
import os
import subprocess

def imageSelector():
 folder = os.path.expanduser("~/wallpaper")

 pictures = os.listdir(folder);
#  print(pictures)

 # random math selection
 selectedPic = random.choices(pictures)
#  print(selectedPic)

 imagePath = f"{folder}/{selectedPic[0]}"
 print(imagePath)


 return imagePath

# imageSelector()
 
# linux command
delete_old_pic_command = subprocess.run("rm ./symlinkImagePath", shell=True, capture_output=True, text=True)

new_pic_command = subprocess.run(f"ln -s '{imageSelector()}' './symlinkImagePath'", shell=True, capture_output=True, text=True)

hyprlock_command = subprocess.run("hyprlock", shell=True, capture_output=True, text=True)
# print(command.stdout)