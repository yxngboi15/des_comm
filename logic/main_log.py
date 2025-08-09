import pyautogui, win32gui, win32con
import pygetwindow as gw



class Bot:
    def __init__(self):
        pass

    def respond(self, input_text):
        return f"{input_text}"
    
    def get_active_window_title(self, title_to_ignore):
        def  enum_window_callback(hwnd, windows):
            if win32gui.IsWindowVisible(hwnd):
                windows.append(hwnd)
            return True
        
        windows = []
        win32gui.EnumWindows(enum_window_callback, windows)


        dialog_hwnd = None
        for hwnd in windows:
            if win32gui.GetWindowText(hwnd) == title_to_ignore:
                dialog_hwnd = hwnd
                break

        if not dialog_hwnd:
            return "dialog window not found"
        
        try:
            hwnd_below = win32gui.GetWindow(dialog_hwnd, win32con.GW_HWNDNEXT)
            while hwnd_below:
                if win32gui.IsWindowVisible(hwnd_below):
                    title = win32gui.GetWindowText(hwnd_below)
                    if title:
                        return title
                    
                hwnd_below = win32gui.GetWindow(hwnd_below, win32con.GW_HWNDNEXT)
            return "No window behind dialog found"
        except Exception as e:
            return f"error {e}"
        
        
   