"""
Steganography CLI - Command Line Interface
Interactive tool for encoding and decoding secret messages in images.
"""

import os
import sys
from steganography import encode_message, decode_message, compare_images, SteganographyError


def print_header():
    """Print the application header"""
    print("\n" + "="*60)
    print("🔐 STEGANOGRAPHY TOOL - LSB Encoding")
    print("="*60)


def print_menu():
    """Print the main menu"""
    print("\n📋 Main Menu:")
    print("  1. Encode a message into an image")
    print("  2. Decode a message from an image")
    print("  3. Compare original and encoded images")
    print("  4. Upload & Get Shareable Link (for WhatsApp)")
    print("  5. Exit")
    print("-" * 60)


def encode_menu():
    """Handle encoding workflow with auto-import"""
    print("\n🔒 ENCODE MESSAGE")
    print("-" * 60)
    
    # Import auto-import functions
    from steganography import create_import_folder, scan_import_folder, display_and_select_image
    
    # Create IMPORT folder if it doesn't exist
    import_folder = create_import_folder()
    
    # Scan for images in IMPORT folder
    print("\n📁 Scanning IMPORT folder...")
    images = scan_import_folder()
    
    image_path = None
    
    if images:
        # Display and select image
        try:
            image_path = display_and_select_image(images)
        except SteganographyError as e:
            print(f"❌ Error: {e}")
            return
    
    # If no images found or user chose manual entry
    if not image_path:
        if not images:
            print(f"\n💡 No images found in IMPORT folder.")
            print(f"   Place images in '{import_folder}' folder for auto-detection,")
            print(f"   or enter the path manually below.\n")
        
        image_path = input("Enter path to original image: ").strip()
        if not os.path.exists(image_path):
            print("❌ Error: Image file not found!")
            return
    
    # Get secret message
    print()
    message = input("Enter secret message to hide: ").strip()
    if not message:
        print("❌ Error: Message cannot be empty!")
        return
    
    # Ask for custom filename
    print()
    custom_name = input("Enter name for encoded file (or press Enter for default): ").strip()
    
    try:
        print("\n⏳ Encoding message...")
        
        # If custom name provided, create custom output path
        if custom_name:
            # Remove extension if user added one
            custom_name = os.path.splitext(custom_name)[0]
            output_path = os.path.join('IMPORT', f'{custom_name}.png')
            result = encode_message(image_path, message, output_path)
        else:
            result = encode_message(image_path, message)
        
        print("\n✅ SUCCESS! Message encoded successfully!")
        print(f"   📁 Saved to: {result['output_path']}")
        print(f"   📊 Message length: {result['message_length']} characters")
        print(f"   📊 Capacity utilization: {result['utilization']}")
        print(f"\n💡 SHARING TIP:")
        print(f"   ✅ BEST: Email (Gmail, Outlook)")
        print(f"   ✅ GOOD: Google Drive, Dropbox, OneDrive, WeTransfer")
        print(f"   ⚠️  OK: Telegram (send as File, disable compression)")
        print(f"   ❌ NEVER: WhatsApp, Facebook (they corrupt files!)")
        print(f"\n   Recipients decode by:")
        print(f"   1. Downloading the file")
        print(f"   2. Placing in IMPORT folder")
        print(f"   3. Running this tool → Decode")
            
    except SteganographyError as e:
        print(f"\n❌ Error: {e}")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


def decode_menu():
    """Handle decoding workflow with auto-selection"""
    print("\n🔓 DECODE MESSAGE")
    print("-" * 60)
    
    # Import functions
    from steganography import scan_import_folder, decode_message
    
    # Scan for all images in IMPORT folder
    print("\n📁 Scanning IMPORT folder for images...")
    all_images = scan_import_folder()
    
    image_path = None
    
    if all_images:
        # Display all images (including downloaded ones)
        print(f"\n📁 Found {len(all_images)} image(s):")
        print("-" * 60)
        
        for i, img in enumerate(all_images, 1):
            # Mark encoded images
            marker = " [Encoded]" if img['name'].startswith('encoded_') else ""
            print(f"  {i}. {img['name']}{marker} ({img['size_str']})")
        
        print(f"  0. Enter path manually")
        print("-" * 60)
        
        try:
            choice = input("\nSelect image number: ").strip()
            
            if choice == '0':
                image_path = input("Enter path to encoded image: ").strip()
            else:
                choice_num = int(choice)
                if 1 <= choice_num <= len(all_images):
                    selected = all_images[choice_num - 1]
                    print(f"✓ Selected: {selected['name']}")
                    image_path = selected['path']
                else:
                    print(f"❌ Error: Invalid selection. Please choose 1-{len(all_images)} or 0.")
                    return
        except ValueError:
            print("❌ Error: Invalid input. Please enter a number.")
            return
    else:
        print("\n💡 No images found in IMPORT folder.")
        print("   Place an encoded image in IMPORT folder, or enter the path manually.\n")
        image_path = input("Enter path to encoded image: ").strip()
    
    if not image_path or not os.path.exists(image_path):
        print("❌ Error: Image file not found!")
        return
    
    try:
        print("\n⏳ Decoding message...")
        message = decode_message(image_path)
        
        print("\n✅ SUCCESS! Hidden message found!")
        print("=" * 60)
        print(f"📨 Secret Message:\n\n{message}\n")
        print("=" * 60)
        
    except SteganographyError as e:
        print(f"\n❌ Error: {e}")
        print("💡 TIP: Make sure this image contains a hidden message.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


def upload_menu():
    """Handle file upload helper - opens browser for manual upload"""
    print("\n📤 UPLOAD & GET SHAREABLE LINK")
    print("-" * 60)
    print("💡 Perfect for sharing via WhatsApp!")
    
    # Import functions
    from steganography import scan_import_folder
    import webbrowser
    import os
    
    # Scan for images in IMPORT folder
    print("\n📁 Scanning IMPORT folder...")
    all_images = scan_import_folder()
    
    if not all_images:
        print("\n💡 No images found in IMPORT folder.")
        print("   Place your encoded image in IMPORT folder first.\n")
        return
    
    # Display images
    print(f"\n📁 Found {len(all_images)} image(s):")
    print("-" * 60)
    
    for i, img in enumerate(all_images, 1):
        marker = " [Encoded]" if img['name'].startswith('encoded_') else ""
        print(f"  {i}. {img['name']}{marker} ({img['size_str']})")
    
    print("-" * 60)
    
    try:
        choice = input("\nSelect image number to upload: ").strip()
        choice_num = int(choice)
        
        if 1 <= choice_num <= len(all_images):
            selected = all_images[choice_num - 1]
            print(f"✓ Selected: {selected['name']}")
            
            # Show upload options
            print("\n📤 UPLOAD OPTIONS:")
            print("-" * 60)
            print("  1. WeTransfer (Recommended)")
            print("  2. Google Drive")
            print("  3. Show file location only")
            print("-" * 60)
            
            upload_choice = input("\nSelect upload method (1-3): ").strip()
            
            if upload_choice == '1':
                print("\n✅ Opening WeTransfer in browser...")
                print(f"📁 File to upload: {selected['path']}")
                print("\nSTEPS:")
                print("  1. Drag and drop the file into WeTransfer")
                print("  2. Click 'Get transfer link'")
                print("  3. Copy the link")
                print("  4. Paste it in WhatsApp!")
                webbrowser.open('https://wetransfer.com')
                
            elif upload_choice == '2':
                print("\n✅ Opening Google Drive in browser...")
                print(f"📁 File to upload: {selected['path']}")
                print("\nSTEPS:")
                print("  1. Click 'New' → 'File upload'")
                print("  2. Select the file")
                print("  3. Right-click uploaded file → Share")
                print("  4. Copy link and paste in WhatsApp!")
                webbrowser.open('https://drive.google.com')
                
            elif upload_choice == '3':
                print(f"\n📁 File location:")
                print(f"   {os.path.abspath(selected['path'])}")
                print("\n💡 You can upload this file to any service you prefer!")
                
            else:
                print("❌ Invalid choice.")
                
        else:
            print(f"❌ Error: Invalid selection. Please choose 1-{len(all_images)}.")
            
    except ValueError:
        print("❌ Error: Invalid input. Please enter a number.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


def compare_menu():
    """Handle image comparison workflow"""
    print("\n🔍 COMPARE IMAGES")
    print("-" * 60)
    
    # Get original image path
    original_path = input("Enter path to original image: ").strip()
    if not os.path.exists(original_path):
        print("❌ Error: Original image file not found!")
        return
    
    # Get encoded image path
    encoded_path = input("Enter path to encoded image: ").strip()
    if not os.path.exists(encoded_path):
        print("❌ Error: Encoded image file not found!")
        return
    
    try:
        print("\n⏳ Comparing images...")
        comparison = compare_images(original_path, encoded_path)
        
        print("\n📊 COMPARISON RESULTS")
        print("-" * 60)
        print(f"   PSNR (Peak Signal-to-Noise Ratio): {comparison['psnr']:.2f} dB")
        print(f"   MSE (Mean Squared Error): {comparison['mse']:.6f}")
        print(f"   Changed pixels: {comparison['changed_pixels']:,} / {comparison['total_pixels']:,}")
        print(f"   Percentage changed: {comparison['change_percentage']:.4f}%")
        print("-" * 60)
        
        if comparison['visually_identical']:
            print("   ✅ Images are visually IDENTICAL!")
            print("   The human eye cannot detect the differences.")
        else:
            print("   ⚠️  Images may show slight differences")
            
    except SteganographyError as e:
        print(f"\n❌ Error: {e}")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


def main():
    """Main application loop"""
    print_header()
    
    while True:
        print_menu()
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '1':
            encode_menu()
        elif choice == '2':
            decode_menu()
        elif choice == '3':
            compare_menu()
        elif choice == '4':
            upload_menu()
        elif choice == '5':
            print("\n👋 Thank you for using Steganography Tool!")
            print("="*60 + "\n")
            sys.exit(0)
        else:
            print("\n❌ Invalid option! Please select 1-5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
        sys.exit(0)
