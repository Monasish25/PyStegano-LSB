"""
Steganography Module - LSB Encoding/Decoding
This module provides functions to hide text messages within images using
Least Significant Bit (LSB) encoding and to extract hidden messages.
"""

import numpy as np
from PIL import Image
import os
import json
from datetime import datetime


def _create_folder_structure(base_folder, subfolder=None):
    """
    Create organized folder structure for storing images.
    
    Args:
        base_folder (str): Base folder name (e.g., 'encoded_images')
        subfolder (str): Optional subfolder name
        
    Returns:
        str: Full path to the created folder
    """
    if subfolder:
        folder_path = os.path.join(base_folder, subfolder)
    else:
        folder_path = base_folder
    
    os.makedirs(folder_path, exist_ok=True)
    return folder_path


def _get_timestamp():
    """
    Generate a formatted timestamp string for folder/file naming.
    
    Returns:
        str: Timestamp in format 'YYYY-MM-DD_HH-MM-SS'
    """
    return datetime.now().strftime('%Y-%m-%d_%H-%M-%S')


def create_import_folder(folder_name='IMPORT'):
    """
    Create IMPORT folder for users to place images for encoding.
    
    Args:
        folder_name (str): Name of the import folder (default: 'IMPORT')
        
    Returns:
        str: Path to the IMPORT folder
    """
    folder_path = _create_folder_structure(folder_name)
    return folder_path


def scan_import_folder(folder_name='IMPORT'):
    """
    Scan IMPORT folder for image files.
    
    Args:
        folder_name (str): Name of the import folder (default: 'IMPORT')
        
    Returns:
        list: List of dictionaries containing image info (path, name, size)
    """
    supported_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')
    images = []
    
    if not os.path.exists(folder_name):
        return images
    
    for filename in os.listdir(folder_name):
        filepath = os.path.join(folder_name, filename)
        
        # Check if it's a file and has supported extension
        if os.path.isfile(filepath) and filename.lower().endswith(supported_extensions):
            file_size = os.path.getsize(filepath)
            images.append({
                'path': filepath,
                'name': filename,
                'size': file_size,
                'size_str': _format_file_size(file_size)
            })
    
    # Sort alphabetically by name
    images.sort(key=lambda x: x['name'].lower())
    return images


def _format_file_size(size_bytes):
    """
    Format file size in human-readable format.
    
    Args:
        size_bytes (int): File size in bytes
        
    Returns:
        str: Formatted file size (e.g., '1.2 MB', '856 KB')
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"


def display_and_select_image(images):
    """
    Display list of images and get user selection.
    
    Args:
        images (list): List of image dictionaries from scan_import_folder()
        
    Returns:
        str: Path to selected image, or None if manual entry selected
        
    Raises:
        SteganographyError: If selection is invalid
    """
    if not images:
        return None
    
    print(f"\n📁 Found {len(images)} image(s) in IMPORT folder:")
    print("-" * 60)
    
    for i, img in enumerate(images, 1):
        print(f"  {i}. {img['name']} ({img['size_str']})")
    
    print(f"  0. Enter path manually")
    print("-" * 60)
    
    try:
        choice = input("\nSelect image number: ").strip()
        
        if choice == '0':
            return None
        
        choice_num = int(choice)
        
        if 1 <= choice_num <= len(images):
            selected = images[choice_num - 1]
            print(f"✓ Selected: {selected['name']}")
            return selected['path']
        else:
            raise SteganographyError(f"Invalid selection. Please choose 1-{len(images)} or 0.")
            
    except ValueError:
        raise SteganographyError("Invalid input. Please enter a number.")


class SteganographyError(Exception):
    """Custom exception for steganography-related errors"""
    pass


def _text_to_binary(text):
    """
    Convert text to binary string representation.
    
    Args:
        text (str): Text to convert
        
    Returns:
        str: Binary representation of the text
    """
    binary = ''.join(format(ord(char), '08b') for char in text)
    return binary


def _binary_to_text(binary):
    """
    Convert binary string to text.
    
    Args:
        binary (str): Binary string to convert
        
    Returns:
        str: Decoded text
    """
    # Split into 8-bit chunks and convert to characters
    chars = []
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        if len(byte) == 8:
            chars.append(chr(int(byte, 2)))
    return ''.join(chars)


def encode_message(image_path, message, output_path=None):
    """
    Encode a secret message into an image using LSB steganography.
    Saves encoded image to IMPORT folder.
    
    Args:
        image_path (str): Path to the input image
        message (str): Secret message to hide
        output_path (str): Optional custom output path. If None, saves to IMPORT folder
        
    Returns:
        dict: Information about the encoding process
        
    Raises:
        SteganographyError: If the message is too long for the image
    """
    try:
        # Load the image
        img = Image.open(image_path)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Convert image to numpy array
        img_array = np.array(img)
        height, width, channels = img_array.shape
        
        # Add delimiter to mark end of message
        delimiter = "<<<END>>>"
        full_message = message + delimiter
        
        # Convert message to binary
        binary_message = _text_to_binary(full_message)
        message_length = len(binary_message)
        
        # Calculate maximum capacity (total pixels * 3 channels)
        max_capacity = height * width * channels
        
        if message_length > max_capacity:
            raise SteganographyError(
                f"Message too long! Maximum capacity: {max_capacity} bits, "
                f"Message requires: {message_length} bits"
            )
        
        # Flatten the image array for easier manipulation
        flat_array = img_array.flatten()
        
        # Encode the message into LSBs
        for i in range(message_length):
            # Clear the LSB and set it to the message bit
            flat_array[i] = (flat_array[i] & 0xFE) | int(binary_message[i])
        
        # Reshape back to original image dimensions
        encoded_array = flat_array.reshape((height, width, channels))
        
        # Save encoded image to IMPORT folder
        if output_path is None:
            # Extract image name without extension
            image_basename = os.path.splitext(os.path.basename(image_path))[0]
            
            # Save to IMPORT folder: IMPORT/encoded_[image_name].png
            output_path = os.path.join('IMPORT', f'encoded_{image_basename}.png')
        
        encoded_img = Image.fromarray(encoded_array.astype('uint8'))
        encoded_img.save(output_path, 'PNG')
        
        return {
            'success': True,
            'message_length': len(message),
            'bits_used': message_length,
            'capacity': max_capacity,
            'utilization': f"{(message_length/max_capacity)*100:.2f}%",
            'output_path': output_path
        }
        
    except FileNotFoundError:
        raise SteganographyError(f"Image file not found: {image_path}")
    except Exception as e:
        raise SteganographyError(f"Encoding failed: {str(e)}")


def decode_message(image_path):
    """
    Decode a hidden message from an image using LSB steganography.
    
    Args:
        image_path (str): Path to the encoded image
        
    Returns:
        str: The decoded secret message
        
    Raises:
        SteganographyError: If decoding fails
    """
    try:
        # Load the image
        img = Image.open(image_path)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Convert image to numpy array
        img_array = np.array(img)
        
        # Flatten the array
        flat_array = img_array.flatten()
        
        # Extract LSBs more efficiently
        delimiter = "<<<END>>>"
        delimiter_binary = _text_to_binary(delimiter)
        delimiter_length = len(delimiter_binary)
        
        # Extract bits in chunks for efficiency
        binary_message = ''
        chunk_size = 8000  # Check every 1000 characters
        
        for i, pixel_value in enumerate(flat_array):
            binary_message += str(pixel_value & 1)
            
            # Check for delimiter periodically (every chunk_size bits)
            if (i + 1) % chunk_size == 0 or i == len(flat_array) - 1:
                if len(binary_message) >= delimiter_length:
                    try:
                        current_text = _binary_to_text(binary_message)
                        if delimiter in current_text:
                            # Extract message without delimiter
                            message = current_text.split(delimiter)[0]
                            return message
                    except:
                        continue
        
        raise SteganographyError("No hidden message found or delimiter missing")
        
    except FileNotFoundError:
        raise SteganographyError(f"Image file not found: {image_path}")
    except SteganographyError:
        raise
    except Exception as e:
        raise SteganographyError(f"Decoding failed: {str(e)}")


def decode_and_save_message(image_path, output_folder='decoded_images'):
    """
    Decode a hidden message from an image and save it to a text file.
    Automatically creates organized folder structure: decoded_images/
    
    Args:
        image_path (str): Path to the encoded image
        output_folder (str): Folder to save decoded messages (default: 'decoded_images')
        
    Returns:
        dict: Contains the decoded message, output file path, and metadata path
        
    Raises:
        SteganographyError: If decoding fails
    """
    try:
        # Decode the message
        message = decode_message(image_path)
        
        # Create output folder: decoded_images/
        folder_path = _create_folder_structure(output_folder)
        
        # Extract image name without extension
        image_basename = os.path.splitext(os.path.basename(image_path))[0]
        
        # Create output file path
        output_file = os.path.join(folder_path, f'decoded_{image_basename}.txt')
        
        # Save decoded message to file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(message)
        
        # Create metadata dictionary
        metadata = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'source_image': os.path.basename(image_path),
            'source_image_path': os.path.abspath(image_path),
            'message_length': len(message),
            'decoded_file': os.path.basename(output_file),
            'decoded_file_path': os.path.abspath(output_file)
        }
        
        # Save metadata to JSON file
        metadata_path = os.path.join(folder_path, f'decode_metadata_{image_basename}.json')
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        
        return {
            'message': message,
            'output_file': output_file,
            'metadata_path': metadata_path,
            'folder_path': folder_path
        }
        
    except SteganographyError:
        raise
    except Exception as e:
        raise SteganographyError(f"Decode and save failed: {str(e)}")


def compare_images(original_path, encoded_path):
    """
    Compare original and encoded images to show visual similarity.
    
    Args:
        original_path (str): Path to the original image
        encoded_path (str): Path to the encoded image
        
    Returns:
        dict: Comparison metrics including PSNR and MSE
    """
    try:
        # Load both images
        original = Image.open(original_path)
        encoded = Image.open(encoded_path)
        
        # Convert to RGB if necessary
        if original.mode != 'RGB':
            original = original.convert('RGB')
        if encoded.mode != 'RGB':
            encoded = encoded.convert('RGB')
        
        # Convert to numpy arrays
        original_array = np.array(original).astype('float64')
        encoded_array = np.array(encoded).astype('float64')
        
        # Calculate Mean Squared Error (MSE)
        mse = np.mean((original_array - encoded_array) ** 2)
        
        # Calculate Peak Signal-to-Noise Ratio (PSNR)
        if mse == 0:
            psnr = float('inf')
        else:
            max_pixel = 255.0
            psnr = 20 * np.log10(max_pixel / np.sqrt(mse))
        
        # Calculate percentage of changed pixels
        diff = np.abs(original_array - encoded_array)
        changed_pixels = np.count_nonzero(diff)
        total_pixels = original_array.size
        change_percentage = (changed_pixels / total_pixels) * 100
        
        return {
            'mse': mse,
            'psnr': psnr,
            'changed_pixels': changed_pixels,
            'total_pixels': total_pixels,
            'change_percentage': change_percentage,
            'visually_identical': psnr > 40  # PSNR > 40 dB is considered visually identical
        }
        
    except Exception as e:
        raise SteganographyError(f"Image comparison failed: {str(e)}")
