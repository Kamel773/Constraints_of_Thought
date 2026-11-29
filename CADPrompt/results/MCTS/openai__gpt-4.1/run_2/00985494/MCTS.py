import cadquery as cq

# Trapezium dimensions
base_length = 0.495408    # Bottom base (along X)
top_length = 0.148743     # Top base (along X)
trapezoid_height = 0.233091  # Height (along Y)
prism_width = 0.744939       # Extrusion width (along Z)

# Calculate Y coordinates for bottom and top bases (centered around origin)
y_bottom = -trapezoid_height / 2
y_top = trapezoid_height / 2

# Calculate X coordinates for left/right of bases (centered around origin)
x_base_left = -base_length / 2
x_base_right = base_length / 2
x_top_left = -top_length / 2
x_top_right = top_length / 2

# Define the 4 points of the trapezium, starting at bottom left and going counterclockwise
points = [
    (x_base_left, y_bottom),   # Bottom left
    (x_base_right, y_bottom),  # Bottom right
    (x_top_right, y_top),      # Top right
    (x_top_left, y_top)        # Top left
]

# Create the 2D trapezium sketch centered at origin
trapezium = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude symmetrically along Z to get the prism, so central plane is at Z=0
prism = trapezium.extrude(prism_width, both=True)

# Export to STL
prism.val().exportStl("MCTS.stl")