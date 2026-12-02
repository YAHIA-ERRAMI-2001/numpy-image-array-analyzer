import numpy as np 

# Part 1: Create as uint8
print('='*40)
print('Part 1: Create')
image = np.array([[2,4,6,8],
                  [10,12,14,16],
                  [18,20,22,24],
                  [26,28,30,31]], dtype=np.uint8)
print(image)

# Part 2: Analyze
print('='*40)
print('Part 2: Stats')
print("min:", image.min(), "max:", image.max())
print("mean:", image.mean(), "std:", image.std())
print("shape:", image.shape)

# Part 3: Min-Max Normalization (Contrast Stretch)
print('='*40)
print('Part 3: Normalize')
# Convert to float32 FIRST so we get decimals, then apply formula
img_float = image.astype(np.float32)
normalized = (img_float - img_float.min()) / (img_float.max() - img_float.min())
print('Normalized (0 to 1):\n', normalized)

# Part 4: Safe Brighten
print('='*40)
print('Part 4: Brighten')
# 1. Cast to int32 to prevent overflow
safe_img = image.astype(np.int32) 
# 2. Add brightness
bright = safe_img + 30 
# 3. Clip and cast back to uint8
clipped_bright = np.clip(bright, 0, 255).astype(np.uint8)
print('Brightened Image:\n', clipped_bright)

# Part 5: Center Crop
print('='*40)
print('Part 5: Crop Center')
center_crop = clipped_bright[1:3, 1:3]
print('Center 2x2:\n', center_crop)