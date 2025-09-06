import tkinter as tk
import math
from stats import DartStats
import numpy as np
from scipy.optimize import dual_annealing


class Dartboard:
    inner_bullseye_r = 9.525
    outer_bullseye_r = 24
    inner_triple_r = 148.5
    outer_triple_r = 160.5
    inner_double_r = 243
    outer_double_r = 255
    board_r = 340  # rounded up a little

    order = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]

    def __init__(self, root):

        self.root = root
        self.root.title("Dartboard")

        # Canvas dimensions
        self.width = 700
        self.height = 700
        self.center_x = self.width // 2
        self.center_y = self.height // 2

        # Create canvas
        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height)
        self.canvas.pack()

        #  Recording throws
        self.throws = []
        self.calculated = False

        self.clear_button = tk.Button(self.root, text="Clear", command=self.clear_darts)
        self.clear_button.pack(side="left", padx=10)

        self.calculate_button = tk.Button(
            self.root, text="Calculate", command=self.calculate_throws
        )
        self.calculate_button.pack(side="left", padx=10)

        self.draw_dartboard()

        # Bind mouse click event
        self.canvas.bind("<Button-1>", self.on_click)

    def draw_dartboard(self):

        # create board
        self.canvas.create_oval(
            self.center_x - self.board_r,
            self.center_y - self.board_r,
            self.center_x + self.board_r,
            self.center_y + self.board_r,
            outline="black",
            fill="gray25",
            tags="board",
        )

        # create alternating arcs
        for i in range(20):
            self.draw_arc(i)

        # create bullseye
        self.canvas.create_oval(
            self.center_x - self.outer_bullseye_r,
            self.center_y - self.outer_bullseye_r,
            self.center_x + self.outer_bullseye_r,
            self.center_y + self.outer_bullseye_r,
            outline="black",
            fill="green4",
            tags="bull",
        )
        self.canvas.create_oval(
            self.center_x - self.inner_bullseye_r,
            self.center_y - self.inner_bullseye_r,
            self.center_x + self.inner_bullseye_r,
            self.center_y + self.inner_bullseye_r,
            outline="black",
            fill="red3",
            tags="bull",
        )

        # divide into sectors
        self.draw_sectors()

        # add numbers
        self.add_numbers()

    def draw_arc(self, i):

        # setup
        angle_step = 360 / 20
        offset = 360 / 20 / 2
        if i % 2 == 0:
            reg_c = "tan"
            mult_c = "green4"
        else:
            reg_c = "gray25"
            mult_c = "red3"

        # double
        self.canvas.create_arc(
            self.center_x - self.outer_double_r,
            self.center_y - self.outer_double_r,
            self.center_x + self.outer_double_r,
            self.center_y + self.outer_double_r,
            start=i * angle_step + offset,
            extent=-angle_step,
            outline="black",
            fill=mult_c,
            tags="board",
        )

        # double - triple
        self.canvas.create_arc(
            self.center_x - self.inner_double_r,
            self.center_y - self.inner_double_r,
            self.center_x + self.inner_double_r,
            self.center_y + self.inner_double_r,
            start=i * angle_step + offset,
            extent=-angle_step,
            outline="black",
            fill=reg_c,
            tags="board",
        )

        # double
        self.canvas.create_arc(
            self.center_x - self.outer_triple_r,
            self.center_y - self.outer_triple_r,
            self.center_x + self.outer_triple_r,
            self.center_y + self.outer_triple_r,
            start=i * angle_step + offset,
            extent=-angle_step,
            outline="black",
            fill=mult_c,
            tags="board",
        )

        # double - bullseye
        self.canvas.create_arc(
            self.center_x - self.inner_triple_r,
            self.center_y - self.inner_triple_r,
            self.center_x + self.inner_triple_r,
            self.center_y + self.inner_triple_r,
            start=i * angle_step + offset,
            extent=-angle_step,
            outline="black",
            fill=reg_c,
            tags="board",
        )

    def draw_sectors(self):

        # add offset to center the first sector
        offset = 360 / 20 / 2
        angle_step = 360 / 20

        for i in range(20):
            angle = math.radians(i * angle_step + offset)

            x_start = self.center_x + self.outer_bullseye_r * math.cos(angle)
            y_start = self.center_y + self.outer_bullseye_r * math.sin(angle)
            x_end = self.center_x + self.outer_double_r * math.cos(angle)
            y_end = self.center_y + self.outer_double_r * math.sin(angle)

            # start from inner_bullseye radius
            self.canvas.create_line(x_start, y_start, x_end, y_end, fill="black")

    def add_numbers(self):
        # add offset to center the first sector

        offset = -90
        angle_step = 360 / 20

        for i in range(20):
            angle = math.radians(i * angle_step + offset)
            x = self.center_x + (self.board_r - 20) * math.cos(angle)
            y = self.center_y + (self.board_r - 20) * math.sin(angle)
            self.canvas.create_text(
                x, y, text=self.order[i], fill="white", font=("Arial", 30), tags="board"
            )

    def on_click(self, event):
        x, y = event.x, event.y
        print(f"Dart thrown at: {x}, {y}; Score: {self.score(x, y)}")

        # draw small red dot for dart thrown
        self.canvas.create_oval(
            x - 5, y - 5, x + 5, y + 5, outline="red", fill="white", tags="dart"
        )

        # save the throw coordinates
        self.throws.append((x, y))

    def record_throws(self):
        self.recording = True
        self.throws = []

    def clear_darts(self):
        self.canvas.delete("dart")
        self.throws = []
        self.calculated = False

        # delete stats as well
        self.canvas.delete("stats")

    def calculate_throws(self):
        # calculate the stats
        self.stats = DartStats(self.throws)
        means, width, height, angle = self.stats.get_confidence_ellipse()
        self.draw_confidence(means[0], means[1], width, height, angle)
        self.calculated = True

        self.minimize_annealing()

    def draw_confidence(self, x_mean, y_mean, width, height, angle):
        # drawing with a set number of points
        points = 100
        t = np.linspace(0, 2 * np.pi, points)

        x_ellipse = (width / 2) * np.cos(t)
        y_ellipse = (height / 2) * np.sin(t)

        angle_rad = np.radians(angle)
        R = np.array(
            [
                [np.cos(angle_rad), -np.sin(angle_rad)],
                [np.sin(angle_rad), np.cos(angle_rad)],
            ]
        )

        ell_rotated = np.dot(R, np.array([x_ellipse, y_ellipse]))
        x_points = ell_rotated[0, :] + x_mean
        y_points = ell_rotated[1, :] + y_mean

        # combine points and draw
        points = []
        for x, y in zip(x_points, y_points):
            points.extend([x, y])

        self.canvas.create_polygon(
            points, outline="blue", width=5, fill="", tags="stats"
        )

    def score(self, x, y):
        # calculate the score of a throw
        dx = x - self.center_x
        dy = self.center_y - y
        dist = math.hypot(dx, dy)
        angle = (math.degrees(math.atan2(-dy, dx)) + 81 + 360) % 360

        # sector = self.order[int((angle - 18) // 18)]
        sector = int(angle // 18) + 1
        if sector == 20:
            sector = 0
        points = self.order[sector]

        if dist <= self.inner_bullseye_r:
            return 50
        elif dist <= self.outer_bullseye_r:
            return 25
        elif dist <= self.inner_triple_r:
            return points
        elif dist <= self.outer_triple_r:
            return 3 * points
        elif dist <= self.inner_double_r:
            return points
        elif dist <= self.outer_double_r:
            return 2 * points
        else:
            return 0

    def expected_score(self, aim_x, aim_y, num_samples=1000):
        if not self.calculated:
            raise ValueError("Calculate throws first")

        means = np.array([aim_x, aim_y])
        samples = np.random.multivariate_normal(
            means, self.stats.cov_matrix, size=num_samples
        )

        # calculate scores
        scores = np.zeros(num_samples)
        for i, sample in enumerate(samples):
            scores[i] = self.score(sample[0], sample[1])

        return scores.mean()

    def neg_expected_score(self, aim_point):
        x, y = aim_point
        return -self.expected_score(x, y, num_samples=5000)

    def minimize_annealing(self):

        bounds = [
            (self.center_x - self.board_r, self.center_x + self.board_r),
            (self.center_y - self.board_r, self.center_y + self.board_r),
        ]

        result = dual_annealing(self.neg_expected_score, bounds, maxiter=1000)

        optimal_aim = result.x
        max_score = -result.fun

        print(f"Optimal aim: {optimal_aim}, max score: {max_score}")
        self.plot_optimal_aim(optimal_aim)

    def plot_optimal_aim(self, optimal_aim):
        x, y = optimal_aim
        self.canvas.create_oval(
            x - 5, y - 5, x + 5, y + 5, outline="black", fill="black", tags="stats"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = Dartboard(root)
    root.mainloop()
