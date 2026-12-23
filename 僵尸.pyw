import tkinter as tk
import math
import random as rd


class Zombie(tk.Tk):
    STAY_MS = 10
    WIDTH = 200
    HEIGHT = 150

    def __init__(self, /) -> None:
        super().__init__()
        self.title("僵尸")
        x = rd.randrange(self.winfo_screenwidth() - self.WIDTH)
        y = rd.randrange(self.winfo_screenheight() - self.HEIGHT)
        self.geometry(f"{self.WIDTH}x{self.HEIGHT}+{x}+{y}")
        self.resizable(False, False)
        self.attributes('-topmost', True)
        tk.Label(self, text="僵尸").pack()
        self.after(self.STAY_MS, self.move)

    def move(self, /) -> None:
        mx, my = self.winfo_pointerxy()
        # 用 geometry 同一坐标系下的窗口位置
        ix = self.winfo_x()
        iy = self.winfo_y()
        iw = self.winfo_width()
        ih = self.winfo_height()
        center_x = ix + iw // 2
        center_y = iy + ih // 2

        dx = mx - center_x
        dy = my - center_y
        dist = math.hypot(dx, dy)
        window_dist = math.ceil(math.hypot(iw / 2, ih / 2))

        if dist > window_dist + 50:
            step = 3
            new_x = ix + round(dx / dist * step)
            new_y = iy + round(dy / dist * step)
            # print(f"{new_x=}, {new_y=}")
            self.geometry(f"+{new_x}+{new_y}")

        self.after(self.STAY_MS, self.move)


if __name__ == "__main__":
    zombie = Zombie()
    zombie.mainloop()
