
import os
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import pandas as pd
from PIL import Image

# Folder path
folder = "/Users/pramodkadam/Documents/GITHUB REPO/ImageAnalyser"

# List to store extracted info
image_info = []

# Supported image formats
extensions = (".jpg", ".png")

# 1. Read all .jpg and .png files
for filename in os.listdir(folder):
    if filename.lower().endswith(extensions):   # Check file extension
        filepath = os.path.join(folder, filename)

        # Open image using PIL
        img = Image.open(filepath)
        width, height = img.size

        # 2. Display the image using matplotlib
        plt.imshow(mpimg.imread(filepath))
        plt.title(filename)
        plt.axis("off")
        plt.show()

        # 3. Store file info in a dictionary
        image_info.append({
            "filename": filename,
            "width": width,
            "height": height,
            "area": width * height
        })

# 4. Determine largest and smallest images based on area
largest_image = max(image_info, key=lambda x: x["area"])
smallest_image = min(image_info, key=lambda x: x["area"])

print("Largest Image:", largest_image)
print("Smallest Image:", smallest_image)

# 5. Save extracted information to CSV
df = pd.DataFrame(image_info)
df.to_csv("image_sizes.csv", index=False)

print("CSV file 'image_sizes.csv' saved successfully!")