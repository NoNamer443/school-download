import tkinter as tk
import math


class Zombie(tk.Tk):
    STAY_MS = 10

    def __init__(self, /) -> None:
        super().__init__()
        self.title("僵尸")
        self.geometry("400x300")
        self.resizable(False, False)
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

        if dist > 300:
            step = 3
            new_x = ix + round(dx / dist * step)
            new_y = iy + round(dy / dist * step)
            # print(f"{new_x=}, {new_y=}")
            self.geometry(f"+{new_x}+{new_y}")

        self.after(self.STAY_MS, self.move)


if __name__ == "__main__":
    zombie = Zombie()
    zombie.mainloop()
