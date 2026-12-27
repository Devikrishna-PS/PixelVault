
# 🔐 SecretPixel – Image Steganography Website

SecretPixel is a web-based cybersecurity application that allows users to hide secret messages inside digital images and retrieve them securely.

The application combines **Image Steganography and Password-Based Encryption** to provide an additional layer of security for private communication.

## ✨ Features

- Hide secret messages inside images.
- Extract hidden messages from encoded images.
- Password-based message encryption and decryption.
- Wrong-password detection.
- Supports English, Malayalam and special characters.
- Download encoded images.
- Cybersecurity-inspired user interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Webpage structure |
| CSS | Website styling |
| JavaScript | Interactive effects |
| Pillow | Image processing |
| Cryptography | Message encryption |
| LSB Steganography | Hiding messages inside images |

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd SecretPixel
```

### 3. Create a virtual environment

```bash
py -m venv venv
```

### 4. Activate the environment

```powershell
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
py app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000
```

## 🔄 How It Works

### Encoding Process

1. Upload an image.
2. Enter a secret message.
3. Set an encryption password.
4. The message is encrypted.
5. The encrypted data is hidden inside the image using LSB steganography.
6. Download the encoded image.

### Decoding Process

1. Upload the encoded image.
2. Enter the original password.
3. Extract the hidden encrypted message.
4. Decrypt the message.
5. Display the original secret message.

## 🔐 Security Concepts

- Image Steganography
- Least Significant Bit (LSB) Technique
- Password-Based Encryption
- Secure Message Extraction

## 📸 Screenshots

Add screenshots of the following pages:

- Home Page
- Encode Page
- Decode Page
- Successful Message Extraction

## 🎯 Project Objective

The main objective of SecretPixel is to demonstrate how cryptography and steganography can be combined to provide secure communication by hiding encrypted information inside digital images.

## 👩‍💻 Developed Using

Python | Flask | Pillow | HTML | CSS | JavaScript

---

**SecretPixel – Hide Your Message. Protect Your Secrets.**
