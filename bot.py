import requests 
import os
import sys
import pyautogui
import time

def changefontWeight():
    pyautogui.keyDown('command')
    pyautogui.press('b')
    pyautogui.keyUp('command')

def setToTitleFont():
    pyautogui.keyDown('command')
    for _ in range(4):
        pyautogui.press('+')
    pyautogui.keyUp('command')

def setToBodyFont():
    pyautogui.keyDown('command')
    for _ in range(2):
        pyautogui.press('-')
    pyautogui.keyUp('command')

def main():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts").json()[:10]
    except Exception:
        sys.exit('Error in fetching the data from the API, please check your url or your internet connection');

    desktopPath = os.path.join(os.path.expanduser('~'), 'Desktop')
    postsPath = os.path.join(desktopPath, 'posts')

    if not os.path.exists(postsPath):
        os.mkdir(postsPath)


    for post in response:
        try:
            fileName = f"post-{post['id']}.txt"
            filePath = os.path.join(postsPath, fileName)
            title = post['title']
            body = post['body']

            # Openning the text editor
            time.sleep(3)
            pyautogui.keyDown('command')
            pyautogui.press('space')
            pyautogui.keyUp('command')
            time.sleep(1)
            pyautogui.write('TextEdit', interval=0.05)
            time.sleep(1)
            pyautogui.press('enter')
            print('TextEdit is opened.')
            time.sleep(1)

            # Creating the file and writing the content (title, and the body)
            pyautogui.hotkey('command', 'n')
            time.sleep(1)
            changefontWeight()
            time.sleep(0.5)
            setToTitleFont()
            time.sleep(0.5)
            pyautogui.write(title, interval=0.05)
            changefontWeight()
            time.sleep(0.5)
            setToBodyFont()
            time.sleep(0.5)

            for _ in range(2):
                pyautogui.press('enter')
            pyautogui.write(body, interval=0.05)
            print(f"Post #{post['id']} is filled with the conntent.")
            time.sleep(1)

            # Saving the file with the prepared naming convention
            pyautogui.hotkey('command', 's')
            time.sleep(1)
            pyautogui.write(filePath, interval=0.05)
            time.sleep(1)
            pyautogui.press('enter')
            time.sleep(1)
            pyautogui.press('enter')
            print(f"File of post #{post['id']} is saved.")
            time.sleep(1)

            # Closing the text editor
            pyautogui.hotkey('command', 'q')
            print('TextEdit is closed.')
            print('-------' * 5)
            time.sleep(2)

        except Exception:
            sys.exit('Error in creating the file and filling with content')

if __name__ == "__main__":
    main()