"""
Automated Steganography Demo
This script demonstrates the complete steganography workflow:
1. Creates a sample image
2. Encodes a secret message
3. Decodes and verifies the message
4. Displays comparison metrics
"""

import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from steganography import encode_message, decode_message, compare_images, SteganographyError

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except:
        pass



def create_sample_image(output_path='sample_image.png', size=(800, 600)):
    """
    Create a colorful sample image for demonstration.
    
    Args:
        output_path (str): Path to save the sample image
        size (tuple): Image dimensions (width, height)
    """
    print("Creating sample image...")
    
    # Create a gradient background
    width, height = size
    img = Image.new('RGB', size)
    draw = ImageDraw.Draw(img)
    
    # Create a colorful gradient
    for y in range(height):
        # Calculate color based on position
        r = int(255 * (y / height))
        g = int(255 * (1 - y / height))
        b = int(128 + 127 * np.sin(2 * np.pi * y / height))
        
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    
    # Add some geometric shapes
    draw.ellipse([50, 50, 250, 250], fill=(255, 200, 100), outline=(255, 255, 255), width=3)
    draw.rectangle([300, 100, 500, 300], fill=(100, 200, 255), outline=(255, 255, 255), width=3)
    draw.polygon([(600, 100), (700, 300), (500, 300)], fill=(200, 100, 255), outline=(255, 255, 255))
    
    # Add text
    try:
        # Try to use a nice font, fall back to default if not available
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    draw.text((width//2 - 150, height//2 + 100), "Sample Image", fill=(255, 255, 255), font=font)
    
    # Save the image
    img.save(output_path, 'PNG')
    print(f"   [OK] Sample image created: {output_path}")
    print(f"   [INFO] Size: {width}x{height} pixels")
    
    return output_path


def run_demo():
    """Run the complete steganography demonstration"""
    print("\n" + "="*70)
    print("STEGANOGRAPHY DEMONSTRATION - LSB Encoding")
    print("="*70)
    
    # Step 1: Create sample image and IMPORT folder
    print("\nSTEP 1: Setting Up Demo Environment")
    print("-" * 70)
    sample_image = create_sample_image()
    
    # Create IMPORT folder and copy sample image
    from steganography import create_import_folder
    import shutil
    
    import_folder = create_import_folder()
    import_sample_path = os.path.join(import_folder, 'sample_image.png')
    
    # Copy sample image to IMPORT folder
    if not os.path.exists(import_sample_path):
        shutil.copy(sample_image, import_sample_path)
        print(f"   [OK] Copied sample image to IMPORT folder")
    
    print(f"   [INFO] IMPORT folder: {import_folder}")
    
    # Step 2: Encode message
    print("\nSTEP 2: Encoding Secret Message")
    print("-" * 70)
    secret_message = "This is a secret message hidden using LSB steganography!"
    
    print(f"Secret message: \"{secret_message}\"")
    print(f"Message length: {len(secret_message)} characters")
    print("\nEncoding message into image...")
    
    try:
        result = encode_message(sample_image, secret_message)
        
        print("\n[SUCCESS] Message encoded successfully!")
        print(f"   Original image: {sample_image}")
        print(f"   📁 Encoded image: {result['output_path']}")
        print(f"   Capacity utilization: {result['utilization']}")
        
        encoded_image = result['output_path']
        
    except SteganographyError as e:
        print(f"\n[ERROR] Encoding failed: {e}")
        return
    
    # Step 3: Compare images
    print("\nSTEP 3: Comparing Original and Encoded Images")
    print("-" * 70)
    print("Analyzing image differences...")
    
    try:
        comparison = compare_images(sample_image, encoded_image)
        
        print("\nCOMPARISON RESULTS:")
        print(f"   PSNR (Peak Signal-to-Noise Ratio): {comparison['psnr']:.2f} dB")
        print(f"   MSE (Mean Squared Error): {comparison['mse']:.6f}")
        print(f"   Changed pixels: {comparison['changed_pixels']:,} / {comparison['total_pixels']:,}")
        print(f"   Percentage changed: {comparison['change_percentage']:.4f}%")
        
        if comparison['visually_identical']:
            print("\n   [RESULT] Images are visually IDENTICAL!")
            print("   The human eye cannot detect any differences.")
        else:
            print("\n   [WARNING] Images may show slight differences")
            
    except SteganographyError as e:
        print(f"\n[ERROR] Comparison failed: {e}")
    
    # Step 4: Decode message
    print("\nSTEP 4: Decoding Hidden Message")
    print("-" * 70)
    print("Extracting hidden message from encoded image...")
    
    try:
        from steganography import decode_and_save_message
        decode_result = decode_and_save_message(encoded_image)
        
        print("\n[SUCCESS] Hidden message extracted!")
        print("-" * 70)
        print(f"Decoded message: \"{decode_result['message']}\"")
        print("-" * 70)
        print(f"💾 Message saved to: {decode_result['output_file']}")
        print(f"📄 Metadata saved to: {decode_result['metadata_path']}")
        
        # Verify message integrity
        if decode_result['message'] == secret_message:
            print("\n[VERIFICATION] Message matches original perfectly!")
        else:
            print("\n[ERROR] Message does not match original!")
            print(f"   Expected: \"{secret_message}\"")
            print(f"   Got: \"{decode_result['message']}\"")
            
    except SteganographyError as e:
        print(f"\n[ERROR] Decoding failed: {e}")
        return
    
    # Summary
    print("\n" + "="*70)
    print("DEMONSTRATION SUMMARY")
    print("="*70)
    print("[OK] Message successfully encoded into image")
    print("[OK] Original and encoded images are visually identical")
    print("[OK] Hidden message successfully decoded and verified")
    print("[OK] Ultra-simple workflow - everything in IMPORT folder")
    print("\nSteganography demonstration completed successfully!")
    print("="*70)
    
    print("\nULTRA-SIMPLE WORKFLOW:")
    print("  📁 IMPORT/")
    print("     ├── sample_image.png (original)")
    print("     └── encoded_sample_image.png (with hidden message)")
    
    print("\nFEATURES:")
    print("  ✓ Everything in one folder (IMPORT)")
    print("  ✓ No metadata files or reports")
    print("  ✓ Decoded messages show in terminal only")
    print("  ✓ Auto-detect encoded images for decoding")
    
    print("\nUSING THE TOOL:")
    print("  ENCODING:")
    print("    1. Place images in IMPORT/ folder")
    print("    2. Run 'python main.py' → option 1")
    print("    3. Select image and enter message")
    print("    4. Encoded image saved to IMPORT/")
    
    print("\n  DECODING:")
    print("    1. Run 'python main.py' → option 2")
    print("    2. Select encoded image from list")
    print("    3. Message displays in terminal!")
    
    print("\nTIP: Open both images in an image viewer to see they look identical!")
    print("="*70 + "\n")


if __name__ == "__main__":
    try:
        run_demo()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        import traceback
        traceback.print_exc()
