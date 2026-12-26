import tkinter as tk
from collections.abc import Callable
from typing import Self


class SubWindow(tk.Toplevel):
    def __init__(self, /, master: tk.Misc, **kw) -> None:
        super().__init__(master, **kw)
        self.__on_close: Callable[[Self], object] = lambda _: None
        self.__label1 = tk.Label(self, text=f"This is Tcl/Tk {tk.TkVersion}\nThis should be a cedilla: \xe7")
        self.__label1.pack()
        self.stringvar = tk.StringVar(self, value="Click me!")
        self.__button = tk.Button(self, textvariable=self.stringvar, command=self.set_note)
        self.__button.pack()
        self.__quit_button = tk.Button(self, text="QUIT", command=self.close)
        self.__quit_button.pack()

    def set_note(self, /) -> None:
        self.stringvar.set(f"[{self.stringvar.get()}]")

    def set_on_close(self, func: Callable[[Self], object]) -> None:
        """设置关闭回调"""
        self.__on_close = func

    def close(self, /) -> None:
        self.destroy()
        self.__on_close(self)


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    windows = set[SubWindow]()


    def sub(window: SubWindow) -> None:
        windows.discard(window)
        if not windows:
            root.destroy()


    for i, j in ((210, 10), (210, 210), (10, 410), (210, 410), (410, 410)):
        window = SubWindow(root)
        window.set_on_close(sub)
        window.geometry(f"+{i}+{j}")
        window.protocol("WM_DELETE_WINDOW", window.close)
        windows.add(window)
    root.mainloop()
