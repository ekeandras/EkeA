import tkinter as tk
from edzestervezo_AE import EdzesAppAE

def main():
    root = tk.Tk()
    root.title("Edzéstervező app - AE")
    app = EdzesAppAE(root)
    root.mainloop()

if __name__ == "__main__":
    main()
