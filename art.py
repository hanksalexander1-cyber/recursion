
from test import Colors
import time
import os


PI = chr(0x2588)
R = Colors.RED + PI * 2 + Colors.RESET
G = Colors.GREEN + PI * 2  + Colors.RESET
W = Colors.WHITE + PI * 2 + Colors.RESET
Y = Colors.YELLOW + PI * 2 + Colors.RESET



def clear_screen():
    # Check the operating system
    if os.name == 'nt':  # For Windows
        _ = os.system('cls')
    else:  # For macOS and Linux
        _ = os.system('clear')


art = [(W, W, W, R, R, R, R, R, W, W, W, W),#1
       (W, W, R, R, R, R, R, R, R, R, R, W),#2
       (W, W, G, G, G, Y, Y, G, Y, W, W, W),#3
       (W,G,Y,G,Y,Y,Y,G,Y,Y,Y,W),#4
       (W,G,G,Y,Y,Y,Y,G,G,G,G,W),#5
       (W,W,W,Y,Y,Y,Y,Y,Y,Y,W,W),#6
       (W,W,G,G,R,G,G,R,G,G,W,W),
       (W,G,G,G,R,G,G,R,G,G,G,W),
       (G,G,G,G,R,R,R,R,G,G,G,G),
       (Y,Y,G,R,Y,R,R,Y,R,G,Y,Y),
       (Y,Y,Y,R,R,R,R,R,R,Y,Y,Y),
       (Y,Y,R,R,R,R,R,R,R,R,Y,Y),
       (W,W,R,R,R,W,W,R,R,R,W,W),
       (W,G,G,G,W,W,W,W,G,G,G,W),
       (G,G,G,G,W,W,W,W,G,G,G,G)]

art2 = [(W,W,W,W,W,W,W,W,W,W,W,W,W,Y,Y,Y),
        (W,W,W,W,W,W,R,R,R,R,R,W,W,Y,Y,Y),
        (W,W,W,W,R,R,R,R,R,R,R,R,R,R,Y,Y),
        (W,W,W,W,G,G,G,Y,Y,G,Y,W,W,R,R,R),
        (W,W,W,G,Y,G,Y,Y,Y,G,Y,Y,Y,R,R,R),
        (W,W,W,G,Y,G,G,Y,Y,Y,G,Y,Y,Y,R,R),
        (W,W,W,G,G,Y,Y,Y,Y,G,G,G,G,G,G,W),
        (W,W,W,W,W,Y,Y,Y,Y,Y,Y,Y,G,W,W,W),
        (W,W,G,G,G,G,G,R,G,G,G,R,G,W,W,W),
        (W,G,G,G,G,G,G,G,R,G,G,G,R,W,W,G),
        (Y,Y,G,G,G,G,G,G,R,R,R,R,R,W,W,G),
        (Y,Y,Y,W,R,R,G,R,R,Y,R,R,Y,R,G,G),
        (W,Y,W,G,R,R,R,R,R,R,R,R,R,R,G,G),
        (W,W,G,G,G,R,R,R,R,R,R,R,R,R,G,G),
        (W,G,G,G,R,R,R,R,R,R,R,W,W,W,W,W,),
        (W,G,W,W,R,R,R,R,W,W,W,W,W,W,W,W)]



def main():
    for I in range(200):
        for I in art:
            print("".join(I))
        time.sleep(.3)
        clear_screen()
        for X in art2:
            print("".join(X))
        time.sleep(.3)
        clear_screen()


if __name__ == "__main__":
    main()