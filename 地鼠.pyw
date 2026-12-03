import tkinter as tk
from tkinter.messagebox import showinfo
from typing import Self
from collections.abc import Callable
import random as rd


type Window = RootWindow | SubWindow
type OnCloseFunc = Callable[[Window], object]


class RootWindow(tk.Tk):
    def __init__(self, /, on_close: OnCloseFunc) -> None:
        super().__init__()
        self.viewer = Viewer(self, on_close)


class SubWindow(tk.Toplevel):
    def __init__(self, /, master: Window, on_close: OnCloseFunc) -> None:
        super().__init__(master)
        self.viewer = Viewer(self, on_close)





class Viewer:
    __slots__ = ("__master", "__label", "__click_button", "__quit_button", "__string_var", "__on_close")
    TEXT = f"This is Tcl/Tk {tk.TkVersion}\nThis should be a cedilla: \xe7"

    def __init__(self, /, master: Window, on_close: Callable[[Window], object] = lambda _: None) -> None:
        self.__master = master
        self.__label = tk.Label(master, text=self.TEXT)
        self.__string_var = tk.StringVar(value="Click me!")
        self.__click_button = tk.Button(master, textvariable=self.__string_var, command=self.set_note)
        self.__quit_button = tk.Button(master, text="QUIT", command=self.close)
        self.__on_close = on_close

        self.__label.pack()
        self.__click_button.pack()
        self.__quit_button.pack()

    def set_note(self, /) -> None:
        self.__string_var.set(f"[{self.__string_var.get()}]")

    def close(self, /) -> None:
        self.__on_close(self.__master)


if __name__ == "__main__":
    windows: list[RootWindow | SubWindow] = []
    coords: list[tuple[int, int]] = [
        # fmt: off
        (10, 10), (310, 10), (610, 10),
        (10, 310), (310, 310), (610, 310),
        (10, 610), (310, 610), (610, 610)
        # fmt: on
    ]
    rd.shuffle(coords)

    times = 0


    def add(w: RootWindow | SubWindow) -> None:
        w.destroy()
        global times
        times += 1
        if isinstance(w, RootWindow):
            showinfo("已关闭所有窗口", f"你花了{times}次关闭所有窗口")


    for x, y in coords:
        window = SubWindow(rd.choice(windows), add) if windows else RootWindow(add)
        window.geometry(f"+{x}+{y}")
        window.protocol("WM_DELETE_WINDOW", lambda w=window: add(w))
        windows.append(window)

    windows[0].mainloop()