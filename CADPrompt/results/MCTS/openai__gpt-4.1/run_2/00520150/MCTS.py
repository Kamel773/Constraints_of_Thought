import cadquery as cq

# Parameters
total_length = 0.75      # Overall length (X)
total_width = 0.75       # Overall width (Y)
height = 0.1875          # Extrusion height
cutout = 0.375           # Size of square cutout (to form the L)
fillet_radius = None     # Set to a float for rounded corners, or None for sharp edges

# L-shaped profile points (starting from lower-left, CCW)
pts = [
    (0, 0),
    (cutout, 0),
    (cutout, total_width - cutout),
    (total_length, total_width - cutout),
    (total_length, total_width),
    (0, total_width),
    (0, 0)
]

result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(height)
)

# Optional fillet (uncomment and set fillet_radius if desired)
if fillet_radius is not None and fillet_radius > 0:
    result = result.edges().fillet(fillet_radius)

# Export as STL
result.val().exportStl("MCTS.stl")