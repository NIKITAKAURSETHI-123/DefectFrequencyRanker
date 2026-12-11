import tkinter as tk

class DefectFrequencyRanker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Defect Frequency Ranker [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        # Defect categories and counts
        self.defects = {
            "Scratch": 0,
            "Dent": 0,
            "Misalignment": 0,
            "Burr": 0
        }

        self._build_ui()
        self._redraw_chart()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(
            header, text="Defect Frequency Ranker Lab",
            font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8"
        ).pack(anchor="w")
        tk.Label(
            header, text="Log incoming manufacturing defects to automatically sort and rank them in a descending frequency chart.",
            font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8"
        ).pack(anchor="w", pady=(2, 0))

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        # Left Column: Canvas Bar Chart Summary
        canvas_container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1)
        canvas_container.pack(side=tk.LEFT, padx=(0, 16), pady=10)

        self.canvas = tk.Canvas(
            canvas_container, width=440, height=360, bg="#FFFFFF", highlightthickness=0
        )
        self.canvas.pack(padx=12, pady=12)

        # Right Column: Defect Logging Buttons & Controls
        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=320)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(
            right_panel, text="Log Defect Types", font=("Segoe UI", 11, "bold"),
            fg="#1E293B", bg="white"
        ).pack(anchor="w", padx=16, pady=(16, 8))

        btn_box = tk.Frame(right_panel, bg="white")
        btn_box.pack(fill=tk.X, padx=16, pady=(0, 16))

        # Defect logging buttons
        for defect_name in self.defects.keys():
            tk.Button(
                btn_box, text=f"+ Log {defect_name}", command=lambda d=defect_name: self._log_defect(d),
                bg="#3B82F6", fg="white", font=("Segoe UI", 9, "bold"),
                relief=tk.FLAT, pady=6, cursor="hand2"
            ).pack(fill=tk.X, pady=(0, 8))

        # Status & Reset Card
        status_card = tk.Frame(right_panel, bg="#F8FAFC", relief=tk.SOLID, bd=1, padx=12, pady=10)
        status_card.pack(fill=tk.BOTH, expand=True, padx=16, pady=(0, 16))

        tk.Label(
            status_card, text="Ranking Summary", font=("Segoe UI", 10, "bold"),
            fg="#475569", bg="#F8FAFC"
        ).pack(anchor="w", pady=(0, 4))

        self.status_lbl = tk.Label(
            status_card, text="Status: Ready to log inspection defects.",
            font=("Segoe UI", 9), fg="#1E293B", bg="#F8FAFC", justify="left", wraplength=260
        )
        self.status_lbl.pack(anchor="w")

        tk.Button(
            right_panel, text="Reset Defect Counts", command=self._reset_counts,
            bg="#64748B", fg="white", font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT, pady=6, cursor="hand2"
        ).pack(side=tk.BOTTOM, fill=tk.X, padx=16, pady=16)

    def _log_defect(self, name):
        self.defects[name] += 1
        self.status_lbl.config(text=f"Logged defect: '{name}'. Chart re-ranked.")
        self._redraw_chart()

    def _reset_counts(self):
        for k in self.defects:
            self.defects[k] = 0
        self.status_lbl.config(text="Status: Defect counters reset.")
        self._redraw_chart()

    def _redraw_chart(self):
        c = self.canvas
        c.delete("all")

        # Sort defects descending by count
        sorted_defects = sorted(self.defects.items(), key=lambda item: item[1], reverse=True)

        c.create_text(220, 25, text="Defect Frequency Pareto Ranking", font=("Segoe UI", 11, "bold"), fill="#1E293B")

        startX = 60
        startY = 70
        max_count = max(list(self.defects.values()) + [5]) # Prevent division by zero

        for i, (name, count) in enumerate(sorted_defects):
            y_pos = startY + (i * 70)
            
            # Label
            c.create_text(startX, y_pos + 20, text=name, font=("Segoe UI", 9, "bold"), anchor="e", fill="#475569")

            # Bar width scaling (max bar width = 250px)
            bar_width = int((count / max_count) * 250)
            
            # Draw bar background track
            c.create_rectangle(startX + 15, y_pos + 8, startX + 265, y_pos + 32, fill="#F1F5F9", outline="")
            
            # Draw active count bar
            if count > 0:
                c.create_rectangle(startX + 15, y_pos + 8, startX + 15 + max(15, bar_width), y_pos + 32, fill="#3B82F6", outline="")

            # Count value text
            c.create_text(startX + 280, y_pos + 20, text=f"{count} ({int((count/max(1, sum(self.defects.values())))*100)}%)" if sum(self.defects.values()) > 0 else "0", font=("Segoe UI", 9, "bold"), anchor="w", fill="#1E293B")

if __name__ == "__main__":
    DefectFrequencyRanker().mainloop()