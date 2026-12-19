import tkinter as tk
import math


class Zombie(tk.Tk):
    def __init__(self, /) -> None:
        super().__init__()
        self.viewer = Viewer(self)


class Viewer:
    __slots__ = ("__master",)
    STAY_MS = 10

    def __init__(self, /, master: Zombie) -> None:
        self.__master = master
        master.title("僵尸")
        master.geometry("400x300")
        master.resizable(False, False)
        tk.Label(master, text="僵尸").pack()
        master.after(self.STAY_MS, self.move)

    def move(self, /) -> None:
        master = self.__master
        mx, my = master.winfo_pointerxy()
        # 用 geometry 同一坐标系下的窗口位置
        ix = master.winfo_x()
        iy = master.winfo_y()
        iw = master.winfo_width()
        ih = master.winfo_height()
        center_x = ix + iw // 2
        center_y = iy + ih // 2

        dx = mx - center_x
        dy = my - center_y
        dist = math.hypot(dx, dy)

        if dist > 300:
            step = 3
            new_x = ix + round(dx / dist * step)
            new_y = iy + round(dy / dist * step)
            master.geometry(f"+{new_x}+{new_y}")

        master.after(self.STAY_MS, self.move)


if __name__ == "__main__":
    zombie = Zombie()
    zombie.mainloop()
