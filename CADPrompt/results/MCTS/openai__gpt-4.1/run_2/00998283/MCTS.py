import cadquery as cq

# Trapezium dimensions
base_length = 0.3         # length of the bottom base
top_length = 0.225       # length of the top base
height = 0.1875           # vertical height between bases
extrude_length = 0.75     # length to extrude (prism length)

# Calculate half-dimensions for centering
base_half = base_length / 2
top_half = top_length / 2
height_half = height / 2

# The y-coordinates for the bottom and top bases
bottom_y = -height / 2
top_y = height / 2

# X-coordinates for the ends of the base and top
bottom_x1 = -base_half
bottom_x2 = base_half
top_x1 = -top_half
top_x2 = top_half

# Create the 2D trapezium profile, centered on XY
trapezium = (
    cq.Workplane("XY")
    .polyline([
        (bottom_x1, bottom_y),  # left-bottom
        (bottom_x2, bottom_y),  # right-bottom
        (top_x2, top_y),        # right-top
        (top_x1, top_y),        # left-top
        (bottom_x1, bottom_y)   # close loop
    ])
    .close()
)

# Extrude the trapezium to form the prism
prism = trapezium.extrude(extrude_length)

# Export to STL
prism.val().exportStl("MCTS.stl")