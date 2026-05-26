import tkinter as tk
from tkinter import ttk
import random
from binary_search_tree import BinarySearchTree
from disjoint_set import DisjointSets


class UnderwaterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Data Structures: Underwater Ecosystem")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)

        self.schools = DisjointSets()
        self.encyclopedia = BinarySearchTree()
        self.populate_encyclopedia()

        self.fish_nodes = {}
        self.fish_counter = 0
        self.selected_fish = None

        self.setup_layout()

    def populate_encyclopedia(self):
        self.encyclopedia.insert("Clownfish",
                                 "Type: Coral Reef Fish\nDiet: Omnivore\nFact: Lives in a symbiotic relationship with toxic sea anemones for protection.")
        self.encyclopedia.insert("Shark",
                                 "Type: Cartilaginous Fish\nDiet: Carnivore\nFact: Apex predator. Has an incredible sense of smell and rows of replaceable teeth.")
        self.encyclopedia.insert("Jellyfish",
                                 "Type: Invertebrate\nDiet: Carnivore\nFact: Drifts along ocean currents. Some species are bioluminescent (glow in the dark).")
        self.encyclopedia.insert("Turtle",
                                 "Type: Marine Reptile\nDiet: Herbivore/Omnivore\nFact: Can travel thousands of miles across oceans and live for over 80 years.")
        self.encyclopedia.insert("Dolphin",
                                 "Type: Marine Mammal\nDiet: Carnivore\nFact: Highly intelligent and social creature. Uses echolocation to navigate and hunt underwater.")
        self.encyclopedia.insert("Anglerfish",
                                 "Type: Deep Sea Fish\nDiet: Carnivore\nFact: Lives in total darkness. Uses a bioluminescent glowing lure on its head to attract prey.")
        self.encyclopedia.insert("Manta Ray",
                                 "Type: Cartilaginous Fish\nDiet: Planktivore\nFact: One of the largest creatures in the ocean. Gentle giants with the largest brain-to-body ratio of any fish.")
        self.encyclopedia.insert("Octopus",
                                 "Type: Cephalopod\nDiet: Carnivore\nFact: Has three hearts, blue blood, and can squeeze through holes the size of a coin.")
        self.encyclopedia.insert("Whale Shark",
                                 "Type: Cartilaginous Fish\nDiet: Planktivore\nFact: The largest fish in the sea. They are gentle filter-feeders with unique spot patterns.")
        self.encyclopedia.insert("Seahorse",
                                 "Type: Bony Fish\nDiet: Carnivore\nFact: Poor swimmers that anchor themselves to coral using their tails. Males carry the eggs.")

    def setup_layout(self):
        self.left_frame = tk.Frame(self.root, width=700, height=600, bg="#112233")
        self.left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(self.left_frame, bg="#0a192f", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.canvas.bind("<Button-1>", self.on_left_click)
        self.canvas.bind("<Shift-Button-1>", self.on_right_click)
        self.canvas.bind("<Button-2>", self.on_right_click)
        self.canvas.bind("<Button-3>", self.on_right_click)

        instructions = "Left-Click: Spawn / Select Fish  |  Shift + Left-Click: Inspect Fish Species (BST)"
        inst_label = tk.Label(self.canvas, text=instructions, fg="#8892b0", bg="#0a192f", font=("Arial", 10, "italic"))
        inst_label.place(x=10, y=10)

        self.right_frame = tk.Frame(self.root, width=300, height=600, bg="#172a45", bd=2, relief=tk.SUNKEN)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.Y)
        self.right_frame.pack_propagate(False)

        sidebar_title = tk.Label(self.right_frame, text="MARINE ENCYCLOPEDIA", fg="#64ffda", bg="#172a45",
                                 font=("Arial", 14, "bold"))
        sidebar_title.pack(pady=15)

        search_label = tk.Label(self.right_frame, text="Search Species:", fg="#e2e8f0", bg="#172a45",
                                font=("Arial", 10))
        search_label.pack(anchor="w", padx=15, pady=5)

        self.search_entry = tk.Entry(self.right_frame, font=("Arial", 11), bg="#0a192f", fg="#ffffff",
                                     insertbackground="white")
        self.search_entry.pack(fill=tk.X, padx=15, pady=5)

        search_btn = tk.Button(self.right_frame, text="Search", bg="#64ffda", fg="#0a192f", activebackground="#a5f3fc",
                               font=("Arial", 10, "bold"), command=self.handle_search)
        search_btn.pack(fill=tk.X, padx=15, pady=10)

        divider = ttk.Separator(self.right_frame, orient='horizontal')
        divider.pack(fill=tk.X, padx=15, pady=10)

        self.output_title = tk.Label(self.right_frame, text="Species Details:", fg="#64ffda", bg="#172a45",
                                     font=("Arial", 11, "bold"))
        self.output_title.pack(anchor="w", padx=15, pady=5)

        self.output_text = tk.Text(self.right_frame, height=12, wrap=tk.WORD, bg="#0a192f", fg="#ccd6f6",
                                   font=("Arial", 11), state=tk.DISABLED, bd=0, padx=10, pady=10)
        self.output_text.pack(fill=tk.X, padx=15, pady=5)

    def display_info(self, title, text):
        self.output_title.config(text=title)
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, text)
        self.output_text.config(state=tk.DISABLED)

    def handle_search(self):
        query = self.search_entry.get().strip()
        if query:
            result = self.encyclopedia.search(query)
            self.display_info(f"BST Result: {query.capitalize()}", result)

    def generate_random_color(self):
        return random.choice(["#38bdf8", "#4ade80", "#f472b6", "#fbbf24", "#c084fc", "#2dd4bf", "#f43f5e"])

    def get_clicked_fish(self, x, y):
        for fish_id, info in self.fish_nodes.items():
            if (x - info["x"]) ** 2 + (y - info["y"]) ** 2 <= 20 ** 2:
                return fish_id
        return None

    def on_left_click(self, event):
        clicked_fish = self.get_clicked_fish(event.x, event.y)

        if clicked_fish is None:
            self.fish_counter += 1
            fish_id = f"Fish_{self.fish_counter}"

            species = random.choice(["Clownfish", "Shark", "Jellyfish", "Turtle", "Dolphin", "Anglerfish", "Manta Ray", "Octopus", "Whale Shark", "Seahorse"])
            color = self.generate_random_color()

            self.schools.make_set(fish_id)
            self.fish_nodes[fish_id] = {"x": event.x, "y": event.y, "color": color, "species": species,
                                        "direction": random.choice([-1, 1])}

            self.selected_fish = None
            self.redraw_canvas()

        else:
            if self.selected_fish is None:
                self.selected_fish = clicked_fish
                self.redraw_canvas()
            elif self.selected_fish == clicked_fish:
                self.selected_fish = None
                self.redraw_canvas()
            else:
                was_merged = self.schools.union(self.selected_fish, clicked_fish)
                if was_merged:
                    leader_id = self.schools.find(clicked_fish)
                    leader_color = self.fish_nodes[leader_id]["color"]

                    for fid in self.fish_nodes:
                        if self.schools.find(fid) == leader_id:
                            self.fish_nodes[fid]["color"] = leader_color

                self.selected_fish = None
                self.redraw_canvas()

    def on_right_click(self, event):
        clicked_fish = self.get_clicked_fish(event.x, event.y)
        if clicked_fish:
            species_type = self.fish_nodes[clicked_fish]["species"]
            description = self.encyclopedia.search(species_type)

            leader = self.schools.find(clicked_fish)
            full_text = f"Identified Species: {species_type}\n\n[Structural Context]:\n• Node Key: {clicked_fish}\n• School Leader: {leader}\n\n[Biological Record]:\n{description}"
            self.display_info(f"Inspecting: {clicked_fish}", full_text)

    def redraw_canvas(self):
        self.canvas.delete("all")

        drawn_pairs = set()
        for id_a, info_a in self.fish_nodes.items():
            for id_b, info_b in self.fish_nodes.items():
                if id_a != id_b and (id_b, id_a) not in drawn_pairs:
                    if self.schools.find(id_a) == self.schools.find(id_b):
                        self.canvas.create_line(info_a["x"], info_a["y"], info_b["x"], info_b["y"], fill="#1e3a8a",
                                                width=2, dash=(4, 4))
                        drawn_pairs.add((id_a, id_b))

        for fish_id, info in self.fish_nodes.items():
            x, y = info["x"], info["y"]
            color = info["color"]

            outline_color = "#ffffff" if fish_id == self.selected_fish else "#0a192f"
            outline_width = 2 if fish_id == self.selected_fish else 1

            direction = info["direction"]
            body_length = 24
            body_height = 14
            tail_size = 10

            tail_points = [
                x - (body_length * direction), y,
                x - ((body_length + tail_size) * direction), y - tail_size,
                x - ((body_length + tail_size) * direction), y + tail_size
            ]
            self.canvas.create_polygon(tail_points, fill=color, outline=outline_color, width=outline_width)

            body_points = [
                x + (body_length * direction), y,
                x, y - body_height,
                x - (body_length * direction), y,
                x, y + body_height
            ]
            self.canvas.create_polygon(body_points, fill=color, outline=outline_color, width=outline_width)

            eye_offset_x = (body_length * 0.5) * direction
            eye_radius = 2.5
            self.canvas.create_oval(
                x + eye_offset_x - eye_radius, y - 3 - eye_radius,
                x + eye_offset_x + eye_radius, y - 3 + eye_radius,
                fill="#ffffff", outline="#000000", width=1
            )

            text_offset_x = -3 * direction
            self.canvas.create_text(x + text_offset_x, y, text=fish_id.replace("Fish_", "#"),
                                    fill="#000000", font=("Arial", 9, "bold"))


if __name__ == "__main__":
    app_root = tk.Tk()
    app = UnderwaterApp(app_root)
    app_root.mainloop()