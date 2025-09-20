# Ubuntu Requests – Image Fetcher 🖼️

> “I am because we are” — Ubuntu Philosophy  

This project is a Python tool for mindfully downloading and organizing images from the internet, inspired by the Ubuntu principles of **Community**, **Respect**, and **Sharing**.

---

## Features

- Prompt user for one or more image URLs.
- Creates a folder `Fetched_Images` if it doesn’t exist.
- Downloads and saves images with appropriate filenames.
- Gracefully handles network or HTTP errors.
- Verifies content is an image before saving.
- Prevents duplicate downloads.
- Adds respectful HTTP headers (User-Agent).

---

## Requirements

- Python 3.7+
- `requests` library

Install with:

```bash
pip install requests
