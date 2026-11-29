import cadquery as cq

# Trapezoid dimensions
base_length = 1.49593
top_length = 0.910569
trapezoid_height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754

# Calculate the x coordinates of base and top edges (centered at origin)
base_x1 = -base_length / 2
base_x2 = base_length / 2
top_x1 = -top_length / 2
top_x2 = top_length / 2
y_base = -trapezoid_height / 2
y_top = trapezoid_height / 2

# Define the trapezoid vertices (counterclockwise)
points = [
    (base_x1, y_base), # Bottom left
    (base_x2, y_base), # Bottom right
    (top_x2, y_top),   # Top right
    (top_x1, y_top)    # Top left
]

# Create the sketch, shift along x, and extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .translate((x_shift, 0, 0))
    .extrude(extrude_width)
)

result.val().exportStl("MCTS.stl")