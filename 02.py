
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import random
import math
from pathlib import Path

# ============================================================
# PROJECT M: BLOOM V6.0
# Interactive Generative Art Studio
# Built with Python standard library only
# ============================================================

WIDTH = 850
HEIGHT = 720
FPS = 30

BG = "#080D24"

PALETTES = {
    "Dreamy Pink": [
        "#FF83B5", "#FFB5D2", "#E9A5FF",
        "#C8A4FF", "#FFE0A3", "#F5C5DE"
    ],
    "Lavender Sky": [
        "#BBA6FF", "#D8B9FF", "#A5DFFF",
        "#E9C7FF", "#FFE0A3", "#F4B9D5"
    ],
    "Ocean Dream": [
        "#70D9D5", "#8EC5FF", "#B9A9FF",
        "#F5B7D2", "#FFE0A3", "#D6F5F0"
    ],
    "Golden Garden": [
        "#FFD27D", "#F5A96A", "#FFB6C9",
        "#D7A6FF", "#A8D8C8", "#FFF0C2"
    ],
    "Midnight": [
        "#A78BFA", "#7C9EFF", "#F0A6CA",
        "#D9B8FF", "#75CDE0", "#FFE0A3"
    ],
}


class BloomStudio:

    def __init__(self, root):
        self.root = root
        self.root.title("Project M: BLOOM | V6.0")
        self.root.geometry("1160x790")
        self.root.minsize(1000, 720)
        self.root.configure(bg="#0B1029")

        self.running = True
        self.animation_id = None
        self.palette_name = tk.StringVar(value="Dreamy Pink")
        self.flower_count = tk.IntVar(value=18)
        self.artwork_seed = None

        self.petals = []
        self.stars = []
        self.colors = PALETTES["Dreamy Pink"]

        self.build_interface()
        self.generate_artwork()
        self.animate()

        self.root.bind("<space>", self.toggle_animation)
        self.root.bind("<r>", self.regenerate)
        self.root.bind("<R>", self.regenerate)
        self.root.bind("<s>", self.save_artwork)
        self.root.bind("<S>", self.save_artwork)

        self.root.protocol("WM_DELETE_WINDOW", self.close)

    # ========================================================
    # INTERFACE
    # ========================================================

    def build_interface(self):

        header = tk.Frame(
            self.root,
            bg="#0B1029",
            pady=12
        )
        header.pack(fill="x", padx=18)

        tk.Label(
            header,
            text="✦  PROJECT M : BLOOM",
            bg="#0B1029",
            fg="#F5C5DE",
            font=("Georgia", 23, "bold")
        ).pack(side="left")

        tk.Label(
            header,
            text="GENERATIVE ART STUDIO  •  V6.0",
            bg="#0B1029",
            fg="#9D9FCB",
            font=("Arial", 9)
        ).pack(side="right", padx=12)

        body = tk.Frame(self.root, bg="#0B1029")
        body.pack(fill="both", expand=True, padx=16, pady=8)

        self.canvas = tk.Canvas(
            body,
            width=WIDTH,
            height=HEIGHT,
            bg=BG,
            highlightthickness=1,
            highlightbackground="#35345E"
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        panel = tk.Frame(
            body,
            bg="#151A38",
            width=245,
            padx=15,
            pady=15
        )
        panel.pack(side="right", fill="y", padx=(12, 0))
        panel.pack_propagate(False)

        self.create_panel(panel)

        footer = tk.Frame(self.root, bg="#0B1029")
        footer.pack(fill="x", padx=20, pady=(0, 10))

        tk.Label(
            footer,
            text="SPACE: Pause  |  R: Regenerate  |  S: Save  |  CLICK: Plant a flower",
            bg="#0B1029",
            fg="#9296BA",
            font=("Arial", 9)
        ).pack(side="left")

        self.status = tk.Label(
            footer,
            text="READY",
            bg="#0B1029",
            fg="#E9A5FF",
            font=("Arial", 9, "bold")
        )
        self.status.pack(side="right")

        self.canvas.bind("<Button-1>", self.canvas_click)

    def create_panel(self, panel):

        def heading(text):
            tk.Label(
                panel,
                text=text,
                bg="#151A38",
                fg="#F5C5DE",
                font=("Arial", 11, "bold")
            ).pack(anchor="w", pady=(17, 7))

        def action(text, command, color="#754B91"):
            tk.Button(
                panel,
                text=text,
                command=command,
                bg=color,
                fg="white",
                activebackground="#A77DBD",
                activeforeground="white",
                relief="flat",
                bd=0,
                cursor="hand2",
                font=("Arial", 10, "bold"),
                pady=9
            ).pack(fill="x", pady=4)

        heading("ARTWORK CONTROLS")

        tk.Label(
            panel,
            text="COLOR PALETTE",
            bg="#151A38",
            fg="#AAA9CF",
            font=("Arial", 9)
        ).pack(anchor="w", pady=(5, 4))

        palette = ttk.Combobox(
            panel,
            textvariable=self.palette_name,
            values=list(PALETTES.keys()),
            state="readonly"
        )
        palette.pack(fill="x")
        palette.bind(
            "<<ComboboxSelected>>",
            self.palette_changed
        )

        heading("FLOWER DENSITY")

        tk.Scale(
            panel,
            from_=6,
            to=35,
            orient="horizontal",
            variable=self.flower_count,
            bg="#151A38",
            fg="white",
            troughcolor="#49436D",
            highlightthickness=0,
            activebackground="#E9A5FF"
        ).pack(fill="x")

        heading("GENERATE")

        action(
            "✦  GENERATE NEW ART",
            self.generate_artwork,
            "#81549B"
        )

        action(
            "❀  PLANT RANDOM FLOWER",
            self.random_flower,
            "#72558D"
        )

        heading("ANIMATION")

        self.pause_button = tk.Button(
            panel,
            text="Ⅱ  PAUSE",
            command=self.toggle_animation,
            bg="#34365D",
            fg="white",
            relief="flat",
            cursor="hand2",
            pady=9
        )
        self.pause_button.pack(fill="x", pady=4)

        action(
            "↻  RESUME",
            self.resume_animation,
            "#34365D"
        )

        heading("EXPORT")

        action(
            "↓  SAVE ARTWORK",
            self.save_artwork,
            "#5D527E"
        )

        heading("ABOUT")

        tk.Label(
            panel,
            text=(
                "PROJECT M: BLOOM\n\n"
                "A little universe of\n"
                "flowers, colors and stars.\n\n"
                "Every generation is unique.\n\n"
                "Made with Python,\n"
                "inspired by M. 🌷"
            ),
            bg="#151A38",
            fg="#B9B7D7",
            font=("Georgia", 10),
            justify="left"
        ).pack(anchor="w", pady=5)

    # ========================================================
    # DRAWING UTILITIES
    # ========================================================

    def clear(self):
        self.canvas.delete("all")
        self.petals.clear()
        self.stars.clear()

    def oval(self, x, y, radius, color, tag=None):
        return self.canvas.create_oval(
            x-radius, y-radius,
            x+radius, y+radius,
            fill=color,
            outline="",
            tags=tag or ()
        )

    def line(self, points, color, width=2):
        return self.canvas.create_line(
            *points,
            fill=color,
            width=width,
            smooth=True,
            capstyle=tk.ROUND,
            joinstyle=tk.ROUND
        )

    # ========================================================
    # BACKGROUND
    # ========================================================

    def draw_background(self):

        # Soft vertical color atmosphere
        top = (12, 14, 39)
        bottom = (29, 15, 49)

        strips = 70

        for i in range(strips):
            t = i / strips

            rgb = tuple(
                int(a + (b-a)*t)
                for a, b in zip(top, bottom)
            )

            color = "#%02x%02x%02x" % rgb

            y1 = int(HEIGHT * i / strips)
            y2 = int(HEIGHT * (i+1) / strips) + 1

            self.canvas.create_rectangle(
                0, y1, WIDTH, y2,
                fill=color,
                outline=color
            )

        # Central soft halo
        for radius in range(180, 15, -15):
            shade = random.choice([
                "#151333",
                "#191438",
                "#20143D",
            ])

            self.canvas.create_oval(
                WIDTH//2-radius,
                HEIGHT//2-radius,
                WIDTH//2+radius,
                HEIGHT//2+radius,
                fill=shade,
                outline=""
            )

    # ========================================================
    # STARS
    # ========================================================

    def draw_stars(self):

        for _ in range(135):
            x = random.randint(5, WIDTH-5)
            y = random.randint(5, HEIGHT-5)

            radius = random.uniform(0.8, 2.1)

            color = random.choice([
                "#FFFFFF",
                "#B8C8FF",
                "#FFD68A",
                "#DAB8FF",
                "#A5DFFF"
            ])

            item = self.oval(x, y, radius, color)

            self.stars.append({
                "id": item,
                "x": x,
                "y": y,
                "base": radius,
                "phase": random.uniform(0, 6.28)
            })

        # Decorative four-point stars
        for _ in range(18):
            x = random.randint(35, WIDTH-35)
            y = random.randint(35, HEIGHT-35)

            size = random.randint(3, 7)

            self.canvas.create_polygon(
                x, y-size*2,
                x+size//2, y-size//2,
                x+size*2, y,
                x+size//2, y+size//2,
                x, y+size*2,
                x-size//2, y+size//2,
                x-size*2, y,
                x-size//2, y-size//2,
                fill="#E5C8FF",
                outline=""
            )

    # ========================================================
    # FLOWERS
    # ========================================================

    def draw_petal(
        self,
        x,
        y,
        angle,
        length,
        width,
        color
    ):

        points = []

        for i in range(25):
            t = i / 24
            r = math.sin(math.pi*t)

            px = width*r
            py = length*t

            rx = px*math.cos(angle) - py*math.sin(angle)
            ry = px*math.sin(angle) + py*math.cos(angle)

            points.extend([x+rx, y-ry])

        for i in range(24, -1, -1):
            t = i / 24
            r = math.sin(math.pi*t)

            px = -width*r
            py = length*t

            rx = px*math.cos(angle) - py*math.sin(angle)
            ry = px*math.sin(angle) + py*math.cos(angle)

            points.extend([x+rx, y-ry])

        self.canvas.create_polygon(
            *points,
            fill=color,
            outline="#F7D5EE",
            width=0.5,
            smooth=True
        )

    def draw_flower(self, x, y, size):

        count = random.randint(7, 10)

        for i in range(count):

            angle = 2*math.pi*i/count

            color = random.choice(self.colors)

            self.draw_petal(
                x,
                y,
                angle,
                size,
                size*0.32,
                color
            )

        self.oval(
            x, y,
            size*0.25,
            "#FFD68A"
        )

        self.oval(
            x, y,
            size*0.11,
            "#FFF3C9"
        )

    def draw_garden(self):

        count = self.flower_count.get()

        positions = [
            (90, 130),
            (WIDTH-90, 130),
            (85, HEIGHT-160),
            (WIDTH-85, HEIGHT-160),
            (190, 80),
            (WIDTH-190, 80),
            (150, HEIGHT-80),
            (WIDTH-150, HEIGHT-80),
        ]

        for x, y in positions:
            self.draw_flower(
                x + random.randint(-18, 18),
                y + random.randint(-18, 18),
                random.randint(13, 24)
            )

        for _ in range(count):

            x = random.randint(30, WIDTH-30)
            y = random.randint(40, HEIGHT-80)

            # Keep the central M relatively clear
            if 285 < x < 565 and 190 < y < 535:
                continue

            self.draw_flower(
                x,
                y,
                random.randint(7, 17)
            )

    # ========================================================
    # DECORATIVE VINES
    # ========================================================

    def draw_vine(self, start_x, start_y, direction):

        points = []

        for i in range(70):

            t = i / 69

            x = start_x + direction*t*210

            y = (
                start_y
                + math.sin(t*math.pi*3)*25
                + t*65
            )

            points.extend([x, y])

        self.canvas.create_line(
            *points,
            fill="#477E75",
            width=3,
            smooth=True
        )

        for i in range(7, 65, 9):

            x = points[i*2]
            y = points[i*2+1]

            angle = random.choice([
                -1, 1
            ])

            leaf_x = x + angle*13
            leaf_y = y - 8

            self.canvas.create_oval(
                leaf_x-4,
                leaf_y-11,
                leaf_x+4,
                leaf_y+11,
                fill="#5B9D83",
                outline=""
            )

    # ========================================================
    # CENTRAL M
    # ========================================================

    def draw_letter_M(self):

        cx = WIDTH//2
        cy = HEIGHT//2 + 5

        points = [
            cx-125, cy+105,
            cx-125, cy-115,
            cx, cy+25,
            cx+125, cy-115,
            cx+125, cy+105
        ]

        # Multiple glow layers
        layers = [
            ("#49305D", 38),
            ("#80517F", 28),
            ("#C17BA7", 19),
            ("#F1B9D5", 10),
            ("#FFF0D4", 4)
        ]

        for color, width in layers:

            self.canvas.create_line(
                *points,
                fill=color,
                width=width,
                smooth=True,
                capstyle=tk.ROUND,
                joinstyle=tk.ROUND
            )

        # Sparkles on the letter
        for x, y in [
            (cx-125, cy-115),
            (cx, cy+25),
            (cx+125, cy-115),
            (cx-125, cy+105),
            (cx+125, cy+105)
        ]:
            self.oval(x, y, 5, "#FFF0D4")

        # Decorative underline
        self.canvas.create_line(
            cx-95, cy+140,
            cx+95, cy+140,
            fill="#C78BBE",
            width=2
        )

    # ========================================================
    # HIDDEN M PATTERNS
    # ========================================================

    def draw_hidden_M(self, x, y, size):

        points = [
            x, y+size,
            x, y,
            x+size/2, y+size*0.55,
            x+size, y,
            x+size, y+size
        ]

        self.canvas.create_line(
            *points,
            fill="#68507F",
            width=2,
            smooth=True
        )

    def draw_hidden_patterns(self):

        locations = [
            (35, 250),
            (WIDTH-75, 245),
            (35, HEIGHT-240),
            (WIDTH-75, HEIGHT-240),
            (WIDTH//2-18, 65)
        ]

        for x, y in locations:
            self.draw_hidden_M(x, y, 32)

    # ========================================================
    # FLOATING PETALS / ANIMATION
    # ========================================================

    def create_floating_petals(self):

        for _ in range(28):

            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)

            size = random.randint(4, 9)

            color = random.choice(self.colors)

            item = self.canvas.create_oval(
                x-size,
                y-size*1.5,
                x+size,
                y+size*1.5,
                fill=color,
                outline=""
            )

            self.petals.append({
                "id": item,
                "x": x,
                "y": y,
                "speed": random.uniform(0.6, 1.8),
                "drift": random.uniform(-0.8, 0.8),
                "phase": random.uniform(0, 6.28)
            })

    def animate(self):

        if self.running:

            for petal in self.petals:

                item = petal["id"]

                dx = (
                    petal["drift"]
                    + math.sin(petal["phase"])*0.5
                )

                dy = petal["speed"]

                self.canvas.move(item, dx, dy)

                petal["phase"] += 0.04

                coords = self.canvas.coords(item)

                if coords and coords[1] > HEIGHT:

                    x = random.randint(20, WIDTH-20)

                    self.canvas.coords(
                        item,
                        x-5, -15,
                        x+5, 15
                    )

                    petal["speed"] = random.uniform(
                        0.6, 1.8
                    )

            # Twinkling stars
            for star in self.stars:

                radius = star["base"] * (
                    0.75 + 0.25*math.sin(
                        star["phase"]
                    )
                )

                x = star["x"]
                y = star["y"]

                self.canvas.coords(
                    star["id"],
                    x-radius,
                    y-radius,
                    x+radius,
                    y+radius
                )

                star["phase"] += 0.055

        self.animation_id = self.root.after(
            1000//FPS,
            self.animate
        )

    # ========================================================
    # GENERATE / INTERACTION
    # ========================================================

    def generate_artwork(self, event=None):

        self.clear()

        self.artwork_seed = random.randint(1, 999999)

        random.seed(self.artwork_seed)

        self.colors = PALETTES[
            self.palette_name.get()
        ]

        self.draw_background()
        self.draw_stars()

        self.draw_vine(15, 230, 1)
        self.draw_vine(WIDTH-15, 230, -1)

        self.draw_vine(15, HEIGHT-220, 1)
        self.draw_vine(WIDTH-15, HEIGHT-220, -1)

        self.draw_garden()
        self.draw_hidden_patterns()
        self.draw_letter_M()

        self.create_floating_petals()
        self.draw_signature()

        self.status.config(
            text=f"ARTWORK #{self.artwork_seed}"
        )

        self.root.update_idletasks()

    def draw_signature(self):

        self.canvas.create_text(
            WIDTH//2,
            HEIGHT-30,
            text="Made with Python, inspired by M.",
            fill="#F5C5DE",
            font=("Georgia", 12, "italic")
        )

    def random_flower(self):

        x = random.randint(35, WIDTH-35)
        y = random.randint(35, HEIGHT-55)

        self.draw_flower(
            x, y,
            random.randint(12, 25)
        )

        self.status.config(
            text="FLOWER PLANTED 🌷"
        )

    def canvas_click(self, event):

        self.draw_flower(
            event.x,
            event.y,
            random.randint(13, 27)
        )

        self.status.config(
            text="A NEW FLOWER BLOOMED"
        )

    def palette_changed(self, event=None):

        self.generate_artwork()

    # ========================================================
    # ANIMATION CONTROLS
    # ========================================================

    def toggle_animation(self, event=None):

        self.running = not self.running

        if self.running:
            self.pause_button.config(
                text="Ⅱ  PAUSE"
            )
            self.status.config(text="ANIMATION RUNNING")
        else:
            self.pause_button.config(
                text="▶  RESUME"
            )
            self.status.config(text="ANIMATION PAUSED")

    def resume_animation(self):

        self.running = True

        self.pause_button.config(
            text="Ⅱ  PAUSE"
        )

        self.status.config(
            text="ANIMATION RUNNING"
        )

    # ========================================================
    # EXPORT ARTWORK
    # ========================================================

    def save_artwork(self, event=None):

        path = filedialog.asksaveasfilename(
            title="Save Project M Artwork",
            defaultextension=".eps",
            filetypes=[
                ("PostScript artwork", "*.eps"),
                ("PNG image", "*.png"),
                ("All files", "*.*")
            ],
            initialfile="Project_M_BLOOM"
        )

        if not path:
            return

        try:

            if path.lower().endswith(".png"):

                # Pillow is optional
                try:
                    from PIL import Image
                except ImportError:
                    messagebox.showwarning(
                        "PNG Export",
                        "Pillow is not installed.\n\n"
                        "Saving as EPS instead.\n"
                        "Install Pillow later with:\n"
                        "pip install pillow"
                    )

                    path = str(
                        Path(path).with_suffix(".eps")
                    )

            self.canvas.postscript(
                file=path,
                colormode="color",
                pagewidth="850p",
                pageheight="720p"
            )

            if path.lower().endswith(".png"):

                from PIL import Image

                image = Image.open(path)
                image.save(path, "PNG")

            messagebox.showinfo(
                "Artwork Saved",
                f"Your artwork was saved:\n{path}"
            )

            self.status.config(
                text="ARTWORK EXPORTED"
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )

    # ========================================================
    # SHUTDOWN
    # ========================================================

    def close(self):

        if self.animation_id is not None:
            self.root.after_cancel(
                self.animation_id
            )

        self.root.destroy()


# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = BloomStudio(root)

    root.mainloop()
