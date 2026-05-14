# Internal Functions for Rip

prefix = "func_"
form = "{}{}"
sprites = ()

def func_number(mem, split, _):
    mem[split[1]] = float(split[2])
    
def func_equation(mem, split, _):
    mem[split[1]] = eval(str(split[2]), mem)
    
def func_change(mem, split, _):
    varName = split[1]
    toChange = split[2]
    
    if varName in mem:
        if type(mem[varName]) is float:
            if toChange in mem:
                val = mem[toChange]
                if (type(val) is float):
                    mem[varName] += val
            else:
                mem[varName] += float(toChange)
    
    
        
        
def func_sprite(mem, split, pyGame):
    spriteData = {}
    spriteData['name'] = split[1]
    spriteData['loaded'] = pyGame.image.load(split[2])
    spriteData['x'] = 0
    spriteData['y'] = 0
    spriteData['direction'] = 90
    spriteData['size'] = 100
    
    if spriteData['loaded']:
        mem[split[1]] = spriteData
    
    print(mem)
    
def func_set_x(mem, split, _):
    sprite = mem[split[1]]
    if sprite != None:
        newX = 0
        argX = split[2]
        if (argX in mem) and (not mem[argX] is None):
            newX = mem[argX]
        else:
            newX = float(argX)
        sprite['x'] = newX
        
def func_set_y(mem, split, _):
    sprite = mem[split[1]]
    if sprite != None:
        newX = 0
        argX = split[2]
        if (argX in mem) and (not mem[argX] is None):
            newX = mem[argX]
        else:
            newX = float(argX)
        sprite['y'] = newX
        
def func_set_dir(mem, split, _):
    sprite = mem[split[1]]
    if sprite != None:
        newX = 0
        argX = split[2]
        if (argX in mem) and (not mem[argX] is None):
            newX = mem[argX]
        else:
            newX = float(argX)
        sprite['direction'] = newX
    
print("Loaded internal functions.")