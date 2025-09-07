<!-- A **README.md** file for the Python Image Downloader Script named ** scripts.py** -->

## Overview
This Python script allows you to download an image from a given URL and save it locally.  
It automatically creates a directory called **`Fetched_Images`** (if it doesn’t exist) and stores the downloaded file there.

The script also includes error handling to deal with invalid URLs, failed connections, and other issues gracefully.

---

## Features
- ✅ Prompts the user for an image URL  
- ✅ Creates a `Fetched_Images` folder if it doesn’t already exist  
- ✅ Downloads the image and saves it with a proper filename  
- ✅ Automatically adds an image extension if missing  
- ✅ Handles errors (invalid URL, connection issues, timeout, etc.)

---

## Requirements
Make sure you have Python installed (version **3.7+** recommended).  
You also need the **requests** library:

```bash
pip install requests
````

---

## Usage

1. Clone or download this repository.
2. Run the script:

```bash
python fetch_image.py
```

3. Enter the image URL when prompted.
4. The downloaded image will be saved in the `Fetched_Images` directory.

---

## Example

```bash
Enter the image URL: https://example.com/sample.jpg
✅ Image saved as Fetched_Images/sample.jpg
```

---

## Error Handling

The script will gracefully handle:

* ❌ Invalid URL format
* ❌ Failed connection (no internet or wrong domain)
* ❌ Timeout errors
* ❌ HTTP errors (404 Not Found, 500 Server Error, etc.)
