import openpyxl
from urllib.parse import quote
import webbrowser
from time import sleep
import pyautogui

webbrowser.open('https://web.whatsapp.com')
sleep(20)

spreadsheet = openpyxl.load_workbook('name_documment.xlsx')
page_clients = spreadsheet['Sheet1']


for line in page_clients.iter_rows(min_row=2): #min_row = -> skip the unnecessary parts, like "name" in row 1
    name = line[0].value
    phone = line[1].value
    due_date = line[2].value

    try: 
        msg = f'Hi, {name}! Automatic message here - Formatted date-> {due_date.strftime("%d/%m/%Y")}!'
        link_msg_whatsapp = f'https://web.whatsapp.com/send?phone={phone}&text={quote(msg)}'
        webbrowser.open(link_msg_whatsapp)
        sleep(15)
        pyautogui.press('enter')
        sleep(8)
        pyautogui.hotkey('ctrl', 'w')
        sleep(8)
    except:
        print(f'It was not possible to send the message to {name}')
        with open('error.csv', 'a', newline='', encoding='utf8') as file:
            file.write(f'{name},{phone}')

pyautogui.hotkey('ctrl', 'w')