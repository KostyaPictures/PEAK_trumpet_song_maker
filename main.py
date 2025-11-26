from time import *
import pyautogui as pag
#from pynput.mouse import Button, Controller
import win32con
from win32api import mouse_event, SetCursorPos

pag.hotkey("Alt","Tab")
sleep(3)



song_pat="998 7-9B-7 6-9B-6 5-6- 565-"
slist=list(song_pat)

while " " in slist:
    to_pop=[]
    for i in range(len(slist)):
        if slist[i]==" ":
            slist.pop(i)
            break

for i in range(len(slist)):
    for a in range(len("AB")):
        if slist[i]=="AB"[a]:
            slist[i]=["10","11"][a]

for i in range(len(slist)):
    if slist[i].isdigit():
        slist[i]=int(slist[i])

print(slist)

last_poss=0
for i in range(len(slist)):
    if type(slist[i])==int:
        #sleep(0.3)
        poss=340*(slist[i]-1)
        mouse_event(win32con.MOUSEEVENTF_MOVE, 0,-(poss-last_poss),0,0)
        last_poss=poss

        mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
        sleep(0.29)

        if i+1!=len(slist) and slist[i+1]=="-":
            sleep(0.29)

        mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
        sleep(.025)



"""sleep(999999)




ss = pag.size()

dx=int(ss.width/2)
dy=int(ss.height/2)
SetCursorPos((dx,dy))
sleep(1)
k=340
mouse_event(win32con.MOUSEEVENTF_MOVE, 0,-1700,0,0)"""
