import tkinter as tk
from tkinter.messagebox import showinfo
import random as rd


class Enderman(tk.Tk):
    STAY_MS = 1000

    def __init__(self, /) -> None:
        super().__init__()
        self.__hp = 5
        tk.Label(self, text="非常逼真的末影人").pack()
        self.title("末影人")
        self.geometry("400x300")
        self.resizable(False, False)
        self.__move_command = self.after(self.STAY_MS, self.move)
        self.__sub_destroy_command: None | str = None
        self.__sub: None | tk.Toplevel = None
        self.protocol("WM_DELETE_WINDOW", self.is_attacked)

    def move(self, /) -> None:
        self.update_idletasks()
        self.geometry(
            f"+{rd.randrange( self.winfo_screenwidth() - self.winfo_width())}+{rd.randint(0, self.winfo_screenheight() - self.winfo_height())}"
        )
        self.__move_command = self.after(self.STAY_MS, self.move)

    def is_attacked(self, /) -> None:
        self.__hp -= 1
        self.after_cancel(self.__move_command)
        if self.__sub_destroy_command is not None and self.__sub is not None and self.__sub.winfo_exists():
            self.__sub.after_cancel(self.__sub_destroy_command)
            self.__sub.destroy()
            self.__sub = None
            self.__sub_destroy_command = None
        if self.__hp <= 0:
            self.destroy()
            showinfo("饿啊", "末影人被你击败了！")
        else:
            self.move()
            self.__sub = tk.Toplevel(self)
            self.__sub.title("饿啊")
            self.__sub.geometry(f"200x100+{self.winfo_x()}+{self.winfo_y()}")
            self.__sub.resizable(False, False)
            tk.Label(self.__sub, text="末影人被你攻击了！").pack()
            self.__sub_destroy_command = self.__sub.after(1000, self.__sub.destroy)


if __name__ == "__main__":
    window = Enderman()
    window.mainloop()
