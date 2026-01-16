def rgb(r, g, b):
    if r < 0 or r == '':
        r = 0
    elif r > 255:
        r = 255
    if g < 0 or g =='':
        g = 0
    elif g > 255:
        g = 255
    if b < 0 or b =='':
        b = 0
    elif b > 255:
        b = 255
    red, green, blue = hex(r)[2:].zfill(2), hex(g)[2:].zfill(2), hex(b)[2:].zfill(2)
    print(red, green, blue)
    return(red + green + blue).upper()
    
    
print(rgb(1,2,3))
