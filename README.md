# 🔐 PyStegano-LSB - Steganography Tool

A robust Python CLI tool for LSB (Least Significant Bit) steganography. Hide secret messages in images with high PSNR (40dB+) and built-in bypasses for social media compression. Perfect for secure communication via WhatsApp, email, or any file-sharing platform!

## ✨ Features

- 🖼️ **Hide messages in images** - Encode secret text into PNG, JPG, BMP, or GIF files
- 🔓 **Decode hidden messages** - Extract secret messages from encoded images
- 👁️ **Visually identical** - Encoded images look exactly like the original (PSNR > 40 dB)
- 📁 **Auto-import folder** - Drag & drop images for easy encoding
- 🎯 **Custom filenames** - Name your encoded files anything you want
- 📤 **Share via WhatsApp** - Built-in upload helper for easy sharing
- 🎨 **Interactive CLI** - User-friendly command-line interface
- 🔍 **Image comparison** - Compare original and encoded images

## 🚀 Quick Start

### Installation

1. **Clone or download this repository**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Basic Usage

1. **Run the tool:**
   ```bash
   python main.py
   ```

2. **Choose an option:**
   - **Option 1:** Encode a message into an image
   - **Option 2:** Decode a message from an image
   - **Option 3:** Compare original and encoded images
   - **Option 4:** Upload & get shareable link (for WhatsApp)
   - **Option 5:** Exit

## 📖 How to Use

### Encoding a Message

1. Place your image in the `IMPORT/` folder
2. Run `python main.py` and select option 1
3. Choose your image from the list
4. Enter your secret message
5. (Optional) Give your encoded file a custom name
6. Done! Encoded image saved to `IMPORT/`

**Example:**
```
Original: IMPORT/vacation.jpg
Encoded:  IMPORT/vacation_secret.png
```

### Decoding a Message

1. Place the encoded image in the `IMPORT/` folder
2. Run `python main.py` and select option 2
3. Choose the encoded image from the list
4. Message displays in the terminal!

### Sharing via WhatsApp

**⚠️ IMPORTANT:** WhatsApp compresses images, which destroys hidden messages!

**✅ SOLUTION:** Use option 4 to get a shareable link:

1. Select option 4 "Upload & Get Shareable Link"
2. Choose your encoded image
3. Select upload method:
   - **WeTransfer** (Recommended) - Opens wetransfer.com
   - **Google Drive** - Opens drive.google.com
4. Upload the file and get a link
5. Share the link via WhatsApp!

**Recipient:**
1. Clicks the link and downloads the file
2. Places it in their `IMPORT/` folder
3. Runs the tool and selects Decode
4. Secret message appears! ✅

## 📁 Project Structure

```
Steganography/
├── IMPORT/                 # Place images here for encoding/decoding
│   └── README.md          # Usage instructions
├── steganography.py       # Core LSB encoding/decoding functions
├── main.py                # Interactive CLI interface
├── demo.py                # Demonstration script
├── file_upload.py         # Upload helper utilities
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🛠️ Technical Details

### LSB Steganography

This tool uses **Least Significant Bit (LSB)** steganography:
- Modifies the least significant bit of each pixel's RGB values
- Changes are imperceptible to the human eye
- Maintains image quality (PSNR > 40 dB)
- Works with any image format (converts to PNG for encoding)

### Capacity

The maximum message length depends on image size:
- **Formula:** `capacity = width × height × 3 (RGB channels)`
- **Example:** A 1920×1080 image can hide ~777,600 characters

### Security Note

⚠️ LSB steganography provides **obscurity, not encryption**:
- Messages are hidden but not encrypted
- Anyone with this tool can decode the message
- For sensitive data, encrypt the message first before encoding

## 📤 Sharing Methods

### ✅ WORKS (Preserves hidden message):
- **Email** (Gmail, Outlook) - Attach as file
- **Google Drive** - Upload and share link
- **Dropbox** - Upload and share link
- **OneDrive** - Upload and share link
- **WeTransfer** - Upload and share link
- **Telegram** - Send as "File" (not photo)

### ❌ DOESN'T WORK (Compresses images):
- WhatsApp (send as photo)
- Facebook Messenger
- Instagram DM
- Snapchat

## 🎯 Use Cases

- 📝 Secure note sharing
- 🔑 Password transmission
- 💬 Private communication
- 🎨 Digital watermarking
- 🕵️ Covert messaging
- 📚 Educational purposes

## 📦 Requirements

- Python 3.7+
- Pillow (PIL) >= 10.0.0
- NumPy >= 1.24.0
- Requests >= 2.31.0

## 💡 Example Workflow

```bash
# 1. Encode a message
$ python main.py
Select option: 1
Select image: vacation.jpg
Enter message: "Meet me at the cafe at 3pm"
Custom name: vacation_plans
✅ Saved to: IMPORT/vacation_plans.png

# 2. Share via Google Drive
Select option: 4
Select image: vacation_plans.png
Choose method: 2 (Google Drive)
# Browser opens → Upload → Get link → Share via WhatsApp

# 3. Recipient decodes
$ python main.py
Select option: 2
Select image: vacation_plans.png
✅ Message: "Meet me at the cafe at 3pm"
```

## 🔧 Troubleshooting

**Q: "No hidden message found" error?**
- Make sure the image contains an encoded message
- Don't use images downloaded from WhatsApp/Facebook (they compress)
- Use the original encoded file

**Q: Upload feature not working?**
- Use the browser-based upload (option 4)
- Manually upload to Google Drive or WeTransfer
- Share the download link via WhatsApp

**Q: Image looks different after encoding?**
- Encoded images are saved as PNG for quality
- The visual difference should be imperceptible
- Use option 3 to compare images

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and improve this tool!

## ⚠️ Disclaimer

This tool is for educational and legitimate privacy purposes only. Users are responsible for complying with applicable laws and regulations.

---

**Made with ❤️ for secure communication**

*Remember: The best encryption is the one nobody knows exists!*
