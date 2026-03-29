import numpy as np
from utils.system_control import mouse_move, mouse_click

class MouseController:
    def __init__(self, screen_w, screen_h, smooth=5):
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.smooth = smooth
        self.prev_x, self.prev_y = 0, 0
        self.curr_x, self.curr_y = 0, 0

    def move(self, x, y, frameR, cam_w, cam_h):
        target_x = np.interp(x, [frameR, cam_w - frameR], [0, self.screen_w])
        target_y = np.interp(y, [frameR, cam_h - frameR], [0, self.screen_h])
        self.curr_x = self.prev_x + (target_x - self.prev_x) / self.smooth
        self.curr_y = self.prev_y + (target_y - self.prev_y) / self.smooth
        mouse_move(self.curr_x, self.curr_y)
        self.prev_x, self.prev_y = self.curr_x, self.curr_y

    def click(self):
        mouse_click()
