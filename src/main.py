import tkinter as tk
from gui.app_gui import PlannerGUI


def main():

    root = tk.Tk()

    app = PlannerGUI(root)

    root.mainloop()


if __name__ == "__main__":

    main()