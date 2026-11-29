import cadquery as cq

# Main square profile dimensions
main_length = 1.1056  # X axis
main_width = 1.22951  # Y axis

# Small rectangle (tab) dimensions
rect_length = 1.76342  # Along X axis (protrudes left/right)
rect_width = 0.368852  # Along Y axis
rect_height = 2 * rect_width  # Along Z axis (for extrusion, but we only extrude the whole sketch)

# Extrusion depth
extrude_depth = 0.122951

# Start a 2D workplane
result = (
    cq.Workplane("XY")
    # Main square (actually a rectangle)
    .rect(main_length, main_width)
    # Left rectangle: center it horizontally on the left edge
    .pushPoints([(-main_length/2, 0)])
    .rect(rect_length, rect_width)
    # Right rectangle: center it horizontally on the right edge
    .pushPoints([(main_length/2, 0)])
    .rect(rect_length, rect_width)
    # Extrude
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("MCTS.stl")