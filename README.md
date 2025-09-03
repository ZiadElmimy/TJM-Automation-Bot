# TJM Automation Bot

## Overview

This project automates the process of fetching posts from an API and saving each post as a separate text file on your desktop using macOS TextEdit. The automation is performed using Python and the `pyautogui` library to simulate keyboard actions.

## Features

- Fetches the first 10 posts from [JSONPlaceholder](https://jsonplaceholder.typicode.com/posts).
- Creates a `posts` folder on your desktop if it does not exist.
- For each post:
  - Opens TextEdit.
  - Creates a new document.
  - Types the post title in bold and larger font.
  - Types the post body in regular font.
  - Saves the document as `post-<id>.txt` in the `posts` folder.
  - Closes TextEdit.

## Requirements

- Python 3.x
- `pyautogui` library
- `requests` library
- macOS (uses TextEdit and macOS keyboard shortcuts)

Install dependencies:
```sh
pip install pyautogui requests
```

## Functions

- `changefontWeight()`: Toggles bold formatting using `command + b`.
- `setToTitleFont()`: Increases font size by pressing `command + '+'` four times to set the font of the title to `16px`.
- `setToBodyFont()`: Decreases font size by pressing `command + '-'` four times to set the font of the title to `14px`.
- `main()`: Includes the full logic of the automation script.