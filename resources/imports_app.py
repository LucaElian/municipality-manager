#########################################################################################################
                                                                                                        #
import subprocess                                                                                       #
                                                                                                        #
import webbrowser                                                                                       #
                                                                                                        #
try:                                                                                                    #
    from PIL import Image                                                                               #
except ImportError:                                                                                     #
    subprocess.call(["pip", "install", "pillow"])                                                       #
                                                                                                        #
try:                                                                                                    #
    import customtkinter as S2                                                                          #
except ImportError:                                                                                     # 
    subprocess.call(["pip", "install", "customtkinter"])                                                #
                                                                                                        #
from database.database import *                                                                         #
                                                                                                        #
                                                                                                        #
                                                                                                        #
S2.set_appearance_mode("dark")                                                                          #
                                                                                                        #
                                                                                                        #
Font = "Proxima Soft"                                                                                   #
                                                                                                        #
#########################################################################################################