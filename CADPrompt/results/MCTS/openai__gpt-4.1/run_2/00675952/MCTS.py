import cadquery as cq

# Parameters
top_length = 0.910569
base_length = 1.49593
height = 0.382114
width = 0.589754
x_offset = 0.026423

# Calculate the half-widths of the top and base for easy point construction
half_base = base_length / 2
half_top = top_length / 2
half_height = height / 2

# Define the 2D points of the centered trapezoid (before shifting),
# assuming the trapezoid is centered at (0, 0) in the XY plane,
# with the base at y = -half_height and the top at y = +half_height
points = [
    (-half_base, -half_height),  # left base
    (half_base, -half_height),   # right base
    (half_top, half_height),     # right top
    (-half_top, half_height)     # left top
]

# Shift all points along the x-axis by x_offset
shifted_points = [ (x + x_offset, y) for (x, y) in points ]

# Create the 2D trapezoid sketch
trapezoid = (
    cq.Workplane("XY")
    .polyline(shifted_points)
    .close()
)

# Extrude to form the prism
prism = trapezoid.extrude(width)

# Export to STL
prism.val().exportStl("MCTS.stl")