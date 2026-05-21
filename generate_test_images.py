import os
import cv2
import numpy as np

# Use the directory of the script to save the files
script_dir = os.path.dirname(os.path.abspath(__file__))
scene_path = os.path.join(script_dir, 'scene.png')
target_path = os.path.join(script_dir, 'target.png')

# Create a 600x600 white scene image
scene = np.full((600, 600, 3), 255, dtype=np.uint8)

# Draw 4 colored squares (candidate regions)
# Square 1: Red (top-left) - in BGR format for cv2
cv2.rectangle(scene, (55, 55), (195, 195), (0, 0, 255), -1)
# Square 2: Green (top-right)
cv2.rectangle(scene, (405, 55), (545, 195), (0, 255, 0), -1)
# Square 3: Blue (bottom-left)
cv2.rectangle(scene, (55, 405), (195, 545), (255, 0, 0), -1)
# Square 4: Yellow (bottom-right)
cv2.rectangle(scene, (405, 405), (545, 545), (0, 255, 255), -1)

# Save scene
cv2.imwrite(scene_path, scene)

# Create a target image which is the green square
target = np.full((140, 140, 3), 255, dtype=np.uint8)
cv2.rectangle(target, (0, 0), (140, 140), (0, 255, 0), -1)
cv2.imwrite(target_path, target)

print(f"Generated {scene_path} and {target_path} successfully!")
