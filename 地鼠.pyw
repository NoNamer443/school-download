import tkinter as tk
from tkinter.messagebox import showinfo
from collections.abc import Callable
import random as rd

type Window = RootWindow | SubWindow
type OnCloseFunc = Callable[[Window], object]
type Coords = list[tuple[int, int]]


class RootWindow(tk.Tk):
    def __init__(self, /, *, on_close: OnCloseFunc) -> None:
        super().__init__()
        self.viewer = Viewer(self, on_close=on_close)


class SubWindow(tk.Toplevel):
    def __init__(self, /, master: Window, *, on_close: OnCloseFunc) -> None:
        super().__init__(master)
        self.viewer = Viewer(self, on_close=on_close)


class Viewer:
    __slots__ = (
        "__master",
        "__label",
        "__click_button",
        "__quit_button",
        "__string_var",
        "__on_close",
        "__weakref__",
    )
    TEXT = f"This is Tcl/Tk {tk.TkVersion}\nThis should be a cedilla: \xe7"

    def __init__(
        self, /, master: Window, *, on_close: OnCloseFunc = lambda _: None
    ) -> None:
        self.__master = master
        self.__label = tk.Label(master, text=self.TEXT)
        self.__string_var = tk.StringVar(value="Click me!")
        self.__click_button = tk.Button(
            master, textvariable=self.__string_var, command=self.set_note
        )
        self.__quit_button = tk.Button(master, text="QUIT", command=self.close)
        self.__on_close = on_close

        self.__label.pack()
        self.__click_button.pack()
        self.__quit_button.pack()

        master.protocol("WM_DELETE_WINDOW", self.close)

    def set_note(self, /) -> None:
        self.__string_var.set(f"[{self.__string_var.get()}]")

    def close(self, /) -> None:
        self.__master.destroy()
        self.__on_close(self.__master)


def make_coords(x_step: int, y_step: int, x_len: int, y_len: int) -> Coords:
    coords: Coords = []
    y = 10
    for _ in range(y_len):
        x = 10
        for _ in range(x_len):
            coords.append((x, y))
            x += x_step
        y += y_step
    return coords


if __name__ == "__main__":
    windows: list[Window] = []
    coords = make_coords(200, 200, 3, 3)
    rd.shuffle(coords)
    times = 0

    def add(w: Window) -> None:
        global times
        times += 1
        if isinstance(w, RootWindow):
            showinfo("已关闭所有窗口", f"你花了{times}次关闭所有窗口")

    for x, y in coords:
        window = (
            SubWindow(rd.choice(windows), on_close=add)
            if windows
            else RootWindow(on_close=add)
        )
        window.geometry(f"+{x}+{y}")
        windows.append(window)

    windows[0].mainloop()
