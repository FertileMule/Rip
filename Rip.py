# Rip

illegalNames = ['__builtins__', 'pyGame']

from copy import deepcopy
import pygame as Game
import tkinter as Tk
import internal_funcs as Functions
import time as Time
import asyncio as Asyncio
from tkinter import ttk as Ttk

Running = False

screen = Tk.Tk()
screen.title("Rip Editor")
screen.resizable(False, False)

editor = Tk.Text(screen, height=16, width=64)
editor.grid(row=0)

thisCode = ""
myMem = {}
myLoops = {}
isRunning = False

gameScreen = None

def Execute(line, num, loopIgnore):
    if len(line) > 0:
        if line[0] == "?":
            return
    else:
        return
    
    split = line.split(" ")
    name = Functions.form.format(Functions.prefix, split[0])
    
    isLoop = False
    inLoop = False
    
    if len(split) >= 2:
        if split[1] == "[":
            isLoop = True
            
   #if line == "]":
    #   return

    if not loopIgnore:
        for loop in myLoops.values():
            print(loop)
            if (num >= loop['start']) and (num <= loop['end']):
                inLoop = True
    
    if isLoop:
        global thisCode
        
        end = num
        while (thisCode[end] != "]"):
            end = end + 1
            if end > len(thisCode):
                print("End of loop not found!")
                break
            
        print(num,"is loop",num+1,end) 
        
        myLoops[len(myLoops) + 1] = {
            'type': split[0],
            'start': num + 1,
            'end': end
        }
    else:
        if inLoop:
            return
        if hasattr(Functions, name):
            func = getattr(Functions, name)
            if type(func).__name__ == "function":
                func(myMem, split, Game)
                myMem.pop('__builtins__', '.')
            else:
                print("Attempt to call internal ".join(type(func).__name__))
        else:
            print("Unknown function -", split[0])
            
async def Stop():
    global gameScreen
    global isRunning
    isRunning = False
    print("Stopping")
    
    Game.quit()
            
async def MainLoop():
    global gameScreen
    global isRunning
    global myMem
    
    font = Game.font.Font(None, 16)
        
    pyGameTexts = {}
    
    while isRunning:
        for event in Game.event.get():
            if event.type == Game.QUIT:
                await Stop()
                break
            
        gameScreen.fill((255, 255, 255))
            
        #print(myLoops)
        
        drawY = 0
        
        for val in myMem.items():
            if type(val) is float:
                pyGameTexts[val[1]] = font.render(f"{str(val[0])}: {str(val[1])}", False, (0, 0, 0)) 
                gameScreen.blit(pyGameTexts[val[1]], (0, drawY * 16))
                drawY = drawY + 0.6
            elif type(val) is int:
                pyGameTexts[val[1]] = font.render(f"{str(val[0])}: {str(val[1])}", False, (0, 0, 0)) 
                gameScreen.blit(pyGameTexts[val[1]], (0, drawY * 16))
                drawY = drawY + 0.6
            elif type(val) is tuple:
                data = val[1]
                if type(data) is dict:
                    if (data['loaded'] != None) and (data['name'] != None):
                        rotated =  Game.transform.rotate(data['loaded'], data['direction'])
                        rect = rotated.get_rect(center=data['loaded'].get_rect().center)
                        print(data['direction'])
                        rect.center = (data['x'] + 240, data['y'] + 180)
                        gameScreen.blit(rotated, rect)
            
        for loop in myLoops.values():
            await Asyncio.sleep(1/30)
            print(loop['start'] == loop['end'])
            if loop['start'] == loop['end']:
                lStart = loop['start']-1
                Execute(thisCode[lStart], lStart, True)
            else:
                for i in range(loop['start']-1, loop['end']):
                    Execute(thisCode[i], i, True)
        
        if isRunning:
            Game.display.flip()

async def Run():
    global isRunning
    global thisCode
    global gameScreen
    
    Game.init()
    Game.display.set_caption("Rip")
    
    gameScreen = Game.display.set_mode((480, 360))
    
    if isRunning:
        return
    
    isRunning = True
    
    code = editor.get("1.0", "end-1c")
    thisCode = code.splitlines()
    
    myMem.clear()
    myLoops.clear()
    
    #myMem['pyGame'] = Game
    
    num = 0
    
    for line in thisCode:
        num = num + 1
        if len(line) != 0:
            #try:
            Execute(line, num, False)
            #except Exception as error:
            #    print("Unable to run line:", error)
                
    print(myMem)
    print(myLoops)
    
    await MainLoop()
    
def DoRun():
    Asyncio.run(Run())
    
def DoStop():
    Asyncio.run(Stop())

run = Tk.Button(screen, text="Run", command=DoRun)
#stop = Tk.Button(screen, text="Stop", command=DoStop)
#save = Tk.Button(screen, text="Save")

run.grid(row=0, column=1, sticky="ne")
#stop.grid(row=0, column=2, sticky="ne")
#save.grid(row=1, column=1, sticky="ne")

screen.mainloop()