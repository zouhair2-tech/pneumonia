import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk, ImageEnhance
import cv2
import numpy as np

class PneumoniaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pneumonia Detection with Clean Zoom")

     
        self.canvas = tk.Canvas(root, width=600, height=600, bg="black")
        self.canvas.pack(side="left")

      
        self.zoom_canvas = tk.Canvas(root, width=600, height=600, bg="white", highlightthickness=1, highlightbackground="black")
        self.zoom_canvas.pack(side="right", padx=10, pady=10)

        self.btn_load = tk.Button(root, text="Load X-ray Image", command=self.load_image)
        self.btn_load.pack(side="top", pady=10)

        self.cv_image_gray = None
        self.cv_image_color = None
        self.img_original_pil = None  

        self.photo = None
        self.zoom_photo = None

        self.rect = None
        self.start_x = None
        self.start_y = None

      
        self.canvas.bind("<ButtonPress-1>", self.on_button_press)
        self.canvas.bind("<B1-Motion>", self.on_move_press)
        self.canvas.bind("<ButtonRelease-1>", self.on_button_release)

    def load_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")])
        if not file_path:
            return

   
        self.cv_image_gray = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
        self.cv_image_color = cv2.imread(file_path) 

        
        pil_gray = Image.fromarray(self.cv_image_gray)
        enhancer = ImageEnhance.Contrast(pil_gray)
        enhanced_img = enhancer.enhance(2.5) 

      
        self.img_original_pil = enhanced_img.copy()

      
        resized = enhanced_img.resize((600, 600), Image.LANCZOS)
        self.photo = ImageTk.PhotoImage(resized)
        self.canvas.create_image(0, 0, anchor="nw", image=self.photo)
        self.canvas.image = self.photo 

    def on_button_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        if self.rect:
            self.canvas.delete(self.rect)
        self.rect = self.canvas.create_rectangle(self.start_x, self.start_y, self.start_x, self.start_y, outline='yellow', width=2)

    def on_move_press(self, event):
        curX, curY = (event.x, event.y)
        self.canvas.coords(self.rect, self.start_x, self.start_y, curX, curY)

    def on_button_release(self, event):
        if not self.rect or not self.img_original_pil:
            return

    
        x1, y1, x2, y2 = self.canvas.coords(self.rect)

       
        scale_x = self.cv_image_gray.shape[1] / 600
        scale_y = self.cv_image_gray.shape[0] / 600

    
        x1, x2 = int(min(x1, x2) * scale_x), int(max(x1, x2) * scale_x)
        y1, y2 = int(min(y1, y2) * scale_y), int(max(y1, y2) * scale_y)

     
        zoom_img = self.img_original_pil.crop((x1, y1, x2, y2))

       
        zoom_img = zoom_img.resize((600, 600), Image.LANCZOS)

       
        self.zoom_photo = ImageTk.PhotoImage(zoom_img)

        self.zoom_canvas.delete("all")
        self.zoom_canvas.create_image(0, 0, anchor="nw", image=self.zoom_photo)
        self.zoom_canvas.image = self.zoom_photo 


if __name__ == "__main__":
    root = tk.Tk()
    app = PneumoniaApp(root)
    root.mainloop()