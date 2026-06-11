# import required modules
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

# Class to handle the GUI and Logic
class ImageSlideshowApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Image Slideshow")
        self.root.geometry("800x600")
        self.root.configure(bg="#2c3e50")

        # Slideshow variables
        self.Image_path = []
        self.current_index = 0
        self.is_playing = True
        self.delay = 3000  # Slideshow speed in milliseconds (3 seconds)
        self.after_id = None

        # Setup GUI Components
        self.create_widgets()
        
        # Prompt user to select a folder immediately
        self.load_folder()

    def create_widgets(self):
        # Image Display Area
        self.image_label = tk.Label(self.root, bg="#2c3e50")
        self.image_label.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Control Panel Frame
        control_frame = tk.Frame(self.root, bg="#34495e")
        control_frame.pack(fill=tk.X, side=tk.BOTTOM, ipady=10)

        # Control Buttons
        self.btn_select = tk.Button(control_frame, text="Open Folder", command=self.load_folder, bg="#3498db", fg="white", font=("Arial", 10, "bold"))
        self.btn_select.pack(side=tk.LEFT, padx=20)

        self.btn_prev = tk.Button(control_frame, text="◀ Prev", command=self.prev_image, state=tk.DISABLED, bg="#ecf0f1")
        self.btn_prev.pack(side=tk.LEFT, padx=10)

        self.btn_play_pause = tk.Button(control_frame, text="Pause", command=self.toggle_play, state=tk.DISABLED, bg="#e67e22", fg="white")
        self.btn_play_pause.pack(side=tk.LEFT, padx=10)

        self.btn_next = tk.Button(control_frame, text="Next ▶", command=self.next_image, state=tk.DISABLED, bg="#ecf0f1")
        self.btn_next.pack(side=tk.LEFT, padx=10)

        # Status Label
        self.status_label = tk.Label(control_frame, text="No images loaded", bg="#34495e", fg="white", font=("Arial", 10))
        self.status_label.pack(side=tk.RIGHT, padx=20)

    def load_folder(self):
        # Stop any running slideshow loops
        if self.after_id:
            self.root.after_cancel(self.after_id)

        # Ask user for directory
        folder_selected = filedialog.askdirectory(title="Select Image Folder")
        if not folder_selected:
            if not self.image_paths:
                self.status_label.config(text="Please select a folder to begin.")
            return

        # Filter out valid image extensions
        valid_extensions = ('.png', '.jpg', '.jpeg', '.gif', '.bmp')
        self.image_paths = [
            os.path.join(folder_selected, f) for f in os.listdir(folder_selected)
            if f.lower().endswith(valid_extensions)
        ]

        if not self.image_paths:
            messagebox.showerror("No Images Found", "The selected folder does not contain any supported images.")
            self.status_label.config(text="No images loaded.")
            return

        # Reset state and enable buttons
        self.current_index = 0
        self.is_playing = True
        self.btn_play_pause.config(text="Pause", state=tk.NORMAL)
        self.btn_prev.config(state=tk.NORMAL)
        self.btn_next.config(state=tk.NORMAL)

        # Display the first image and kick off loop
        self.display_image()
        self.start_slideshow_loop()

    def display_image(self):
        if not self.image_paths:
            return

        # Load raw image
        img_path = self.image_paths[self.current_index]
        pil_image = Image.open(img_path)

        # Calculate bounding dimensions based on window size
        window_width = self.image_label.winfo_width()
        window_height = self.image_label.winfo_height()
        
        # Fallback dimensions if window layout hasn't fully rendered yet
        if window_width < 10 or window_height < 10:
            window_width, window_height = 780, 500

        # Resize image cleanly keeping aspect ratio
        pil_image.thumbnail((window_width, window_height), Image.Resampling.LANCZOS)
        
        # Convert to a format Tkinter understands
        tk_image = ImageTk.PhotoImage(pil_image)
        
        # Update widget and keep an explicit reference to prevent garbage collection
        self.image_label.config(image=tk_image)
        self.image_label.image = tk_image

        # Update counter tracking info
        self.status_label.config(text=f"Image {self.current_index + 1} of {len(self.image_paths)}")

    def start_slideshow_loop(self):
        if self.is_playing:
            self.after_id = self.root.after(self.delay, self.auto_next_image)

    def auto_next_image(self):
        if self.is_playing:
            self.current_index = (self.current_index + 1) % len(self.image_paths)
            self.display_image()
            self.start_slideshow_loop()

    def toggle_play(self):
        if self.is_playing:
            self.is_playing = False
            self.btn_play_pause.config(text="Play", bg="#2ecc71")
            if self.after_id:
                self.root.after_cancel(self.after_id)
        else:
            self.is_playing = True
            self.btn_play_pause.config(text="Pause", bg="#e67e22")
            self.start_slideshow_loop()

    def next_image(self):
        if self.image_paths:
            # Temporarily interrupt loop if manual button clicked
            if self.after_id:
                self.root.after_cancel(self.after_id)
            self.current_index = (self.current_index + 1) % len(self.image_paths)
            self.display_image()
            self.start_slideshow_loop()

    def prev_image(self):
        if self.image_paths:
            if self.after_id:
                self.root.after_cancel(self.after_id)
            self.current_index = (self.current_index - 1) % len(self.image_paths)
            self.display_image()
            self.start_slideshow_loop()

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageSlideshowApp(root)
    root.mainloop()