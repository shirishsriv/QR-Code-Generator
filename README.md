# QR Code Generator

A simple and elegant web application that generates QR codes from text or URLs using Streamlit.

## Description

This application allows users to:
- Enter any text or URL
- Generate a QR code in real-time
- Preview the generated QR code
- Download the QR code as a PNG image

## Features

✨ **Easy to Use** - Simple and intuitive user interface
📱 **Real-time Generation** - QR code generates instantly as you type
🖼️ **Preview** - View the generated QR code before downloading
⬇️ **Download** - Save the QR code as a PNG file
🔗 **URL Support** - Works with any text or URL

## Requirements

- Python 3.x
- streamlit
- qrcode[pil]

## Installation

1. Clone the repository:
```bash
git clone https://github.com/shirishsriv/QR-Code-Generator.git
cd QR-Code-Generator
```

2. Install dependencies:
```bash
pip install streamlit qrcode[pil]
```

## Usage

Run the application using Streamlit:

```bash
streamlit run app.py
```

Then:
1. Enter any text or URL in the input field
2. The QR code will be generated automatically
3. Preview your QR code
4. Click "Download QR" button to save the QR code as `qrcode.png`

## Technical Details

- **Framework**: Streamlit - for creating the web interface
- **QR Code Library**: qrcode - for generating QR codes
- **Image Format**: PNG - for QR code output
- **Encoding**: Supports any text or URL

## Example

Enter a URL like `https://github.com` and the app will instantly generate a scannable QR code that links to that URL.

## License

This project is open source and available under the MIT License.

## Author

[shirishsriv](https://github.com/shirishsriv)
