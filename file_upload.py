"""
File upload utilities for sharing encoded images.
Provides functions to upload files to File.io and get shareable links.
"""

import requests
import os


def upload_to_fileio(file_path):
    """
    Upload a file to 0x0.st and get a shareable link.
    
    Args:
        file_path (str): Path to the file to upload
        
    Returns:
        dict: Upload result with 'success', 'link', and optional 'error'
        
    Example:
        result = upload_to_fileio('IMPORT/encoded_image.png')
        if result['success']:
            print(f"Link: {result['link']}")
    """
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            return {
                'success': False,
                'error': f"File not found: {file_path}"
            }
        
        # Get file size
        file_size = os.path.getsize(file_path)
        file_size_mb = file_size / (1024 * 1024)
        
        # 0x0.st has a 512MB limit
        if file_size_mb > 512:
            return {
                'success': False,
                'error': f"File too large ({file_size_mb:.1f} MB). Maximum is 512 MB."
            }
        
        print(f"   📤 Uploading {os.path.basename(file_path)} ({file_size_mb:.2f} MB)...")
        
        # Upload to 0x0.st
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(
                'https://0x0.st',
                files=files,
                timeout=60
            )
        
        # Check response
        if response.status_code == 200:
            # 0x0.st returns the URL directly as plain text
            link = response.text.strip()
            
            # Validate the link
            if link.startswith('https://0x0.st/'):
                return {
                    'success': True,
                    'link': link,
                    'expiry': '365 days'
                }
            else:
                return {
                    'success': False,
                    'error': f"Upload returned invalid link: {link}"
                }
        else:
            return {
                'success': False,
                'error': f"Upload failed with status code {response.status_code}"
            }
            
    except requests.exceptions.Timeout:
        return {
            'success': False,
            'error': "Upload timed out. Please check your internet connection."
        }
    except requests.exceptions.RequestException as e:
        return {
            'success': False,
            'error': f"Network error: {str(e)}"
        }
    except Exception as e:
        return {
            'success': False,
            'error': f"Upload failed: {str(e)}"
        }
