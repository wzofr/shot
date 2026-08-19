from datetime import datetime
import pyscreenshot
import os
import uuid

COORDS = (211, 171, 1126, 662)

def take_screenshot(outDir: str) -> str:
    os.makedirs(outDir, exist_ok=True)
    
    temp_id = str(uuid.uuid4())
    final_path = os.path.join(outDir, f"{temp_id}.png")
    
    image = pyscreenshot.grab(bbox=COORDS)
    image.save(final_path)
    
    return final_path
