import cadquery as cq

# Step 1: Define trapezium base parameters
base_length = 0.495408  # Length of the bottom side
top_length = 0.148743   # Length of the top side
height = 0.233091       # Height from base to top
prism_width = 0.744939  # Extrusion width (prism thickness)

# Step 2: Calculate corner points for the trapezium
# The trapezium is centered at the origin for symmetric extrusion
# Place base at y = -height/2, top at y = +height/2
base_y = -height / 2
top_y = height / 2
base_x1 = -base_length / 2
base_x2 = base_length / 2
top_x1  = -top_length / 2
top_x2  = top_length / 2

# Trapezium vertices (clockwise, starting from lower left)
pts = [
    (base_x1, base_y),    # Lower left
    (base_x2, base_y),    # Lower right
    (top_x2,  top_y),     # Upper right
    (top_x1,  top_y)      # Upper left
]

# Step 3: Create the trapezium profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(prism_width, both=True)
)

# Export the solid to STL
result.val().exportStl("Const.stl")