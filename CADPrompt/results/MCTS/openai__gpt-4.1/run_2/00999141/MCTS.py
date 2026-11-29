import cadquery as cq

# Trapezium parameters
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
top_shift = 0.009237  # Shift of the top edge right from the center of the bottom edge
extrude_height = 0.011084
final_left_shift = 0.018474

# Calculate the 2D coordinates of the trapezium's four corners
# Bottom edge is centered at x=0, y=0
y0 = 0.0
y1 = height
# Bottom edge endpoints
x0_left = -bottom_length / 2
x0_right = bottom_length / 2
# Top edge endpoints
x1_left = -top_length / 2 + top_shift
x1_right = top_length / 2 + top_shift

# Define the points in order (counter-clockwise)
points = [
    (x0_left, y0),          # Bottom left
    (x0_right, y0),         # Bottom right
    (x1_right, y1),         # Top right
    (x1_left, y1)           # Top left
]

# Build the 2D sketch
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_height)
    .translate((-final_left_shift, 0, 0))
)

# Export as STL
result.val().exportStl("MCTS.stl")