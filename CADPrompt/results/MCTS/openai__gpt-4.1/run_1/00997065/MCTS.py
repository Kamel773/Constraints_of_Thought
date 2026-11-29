import cadquery as cq

# Main square dimensions
main_length = 1.1056  # along X
main_width = 1.22951  # along Y

# Small rectangle dimensions
rect_length = 1.76342  # along X (sticks out left/right)
rect_width = 0.368852  # along Y
rect_height = rect_width * 2  # As per description

# Extrusion depth
extrude_depth = 0.122951

# Begin the 2D sketch
result = (
    cq.Workplane("XY")
    # Draw the main square (rectangle)
    .rect(main_length, main_width)
    # Left rectangle: Centered on the left edge
    .pushPoints([(-main_length/2, 0)])
    .rect(rect_length, rect_height)
    # Right rectangle: Centered on the right edge
    .pushPoints([(main_length/2, 0)])
    .rect(rect_length, rect_height)
    # Extrude the closed profile
    .extrude(extrude_depth)
)

# Export to STL
result.val().exportStl("MCTS.stl")