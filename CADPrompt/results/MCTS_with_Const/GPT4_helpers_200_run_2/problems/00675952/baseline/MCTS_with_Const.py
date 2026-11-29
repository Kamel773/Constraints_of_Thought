import cadquery as cq

# Dimensions
base_length = 1.49593
_top_length = 0.910569
height = 0.382114
x_shift = 0.026423
extrude_width = 0.589754

# Calculate half-lengths for convenience
half_base = base_length / 2
half_top = _top_length / 2

# Y-coordinates: base at y=0, top at y=height
# Trapezoid vertices BEFORE shift
# Bottom left, bottom right, top right, top left
pts = [
    (-half_base, 0),
    (half_base, 0),
    (half_top, height),
    (-half_top, height)
]

# Apply x-axis shift to all points
pts_shifted = [ (x + x_shift, y) for (x, y) in pts ]

# Build the 2D sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts_shifted)
    .close()
    .extrude(extrude_width)
)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")