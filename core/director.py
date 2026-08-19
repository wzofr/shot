from core.scripts.take_screenshot import take_screenshot
from core.scripts.compare_images import compare_images
from core.scripts.set_interval import set_interval

import os
import shutil
from datetime import datetime

CURRENT_DATE = datetime.today().strftime('%Y-%m-%d')

class Director:
    def __init__(self, rootImages: str):
        self.rootImages = os.path.join('.', 'screenshots', rootImages, CURRENT_DATE)
        self.lastPathImge = ''
        self.lastIndexImage = 0
        
        os.makedirs(self.rootImages, exist_ok=True)
    
    def _move_img(self, path: str) -> str:
        route = os.path.join(self.rootImages, f'image_{self.lastIndexImage+1}.png')
        shutil.copy(path, route)
        self._del_img(path)
        return route
    
    def _del_img(self, path: str):
        if os.path.exists(path):
            os.remove(path)
    
    def exe(self):
        def __go():
            pathTempImg = take_screenshot('./screenshots/temp')
            
            if self.lastIndexImage == 0: 
                self.lastPathImge = self._move_img(pathTempImg)
            else:
                is_equal = compare_images(pathTempImg, self.lastPathImge) 
                
                if not is_equal:
                    self.lastPathImge = self._move_img(pathTempImg)
                    print(f"Image N°{self.lastIndexImage + 1} saved")
                else:
                    self._del_img(pathTempImg)
                    print(f"Image N°{self.lastIndexImage + 1} discarded (unchanged)")
            self.lastIndexImage += 1
            
        set_interval(__go, 2)