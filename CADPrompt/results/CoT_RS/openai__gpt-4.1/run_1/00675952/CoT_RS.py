import cadquery as cq

# Trapezoid dimensions
base = 1.49593        # bottom length
_top = 0.910569       # top length
trap_height = 0.382114  # vertical height
x_shift = 0.026423    # shift along x-axis
extrude_width = 0.589754  # extrusion width

# Calculate half-widths for centering
base_half = base / 2
_top_half = _top / 2

# Define the 2D trapezoid points (centered at origin, then shift along x)
# Vertices are in order: lower left, lower right, upper right, upper left
points = [
    (-base_half, -trap_height/2),  # lower left
    (base_half, -trap_height/2),   # lower right
    (_top_half,  trap_height/2),   # upper right
    (-_top_half, trap_height/2)    # upper left
]

# Shift all points along x-axis by x_shift
points_shifted = [ (x + x_shift, y) for (x, y) in points ]

# Make the 2D profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(points_shifted)
    .close()
    .extrude(extrude_width)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
