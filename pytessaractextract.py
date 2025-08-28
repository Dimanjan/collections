import os
from PIL import Image
import pytesseract

# Set the path to the Tesseract executable
pytesseract.pytesseract.tesseract_cmd = '/opt/homebrew/opt/tesseract/bin/tesseract'

# Define the folder path containing images
folder_path = '/Users/clamphook/Downloads/biswa bhugol'

# Define the output file
output_file = '/Users/clamphook/Downloads/biswa_bhugol_output.txt'

# Open the output file in write mode
with open(output_file, 'w', encoding='utf-8') as f_out:
    # Loop through all files in the folder
    for filename in os.listdir(folder_path):
        # Check if the file is an image (jpg, png, etc.)
        if filename.endswith(('.jpg', '.jpeg', '.png', '.tiff')):
            # Full path to the image
            image_path = os.path.join(folder_path, filename)

            # Load the image
            img = Image.open(image_path)

            # Perform OCR with Nepali language
            text = pytesseract.image_to_string(img, lang='nep')

            # Write the filename and OCR result to the output file
            f_out.write(f"File: {filename}\n")
            f_out.write(text)
            f_out.write("\n\n" + "-"*40 + "\n\n")  # Separator between files

print(f"OCR completed. Results saved to {output_file}")
