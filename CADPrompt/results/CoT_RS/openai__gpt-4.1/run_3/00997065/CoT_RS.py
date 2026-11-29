import cadquery as cq

# Dimensions (all in units as specified)
square_length = 1.1056
square_width = 1.22951
side_rect_length = 1.76342   # along Y	since 'length' is usually Y	square is length x width
side_rect_width = 0.368852   # along X
side_rect_height = 2 * side_rect_width  # Height in Z	extrusion is separate
extrude_depth = 0.122951

# Create the top profile as a 2D sketch
result = (
    cq.Workplane("XY")
    # Draw the main square
    .rect(square_width, square_length)
    # Left rectangle (centered along Y)
    .pushPoints([(-(square_width/2 + side_rect_width/2), 0)])
    .rect(side_rect_width, side_rect_length)
    # Right rectangle (centered along Y)
    .pushPoints([( (square_width/2 + side_rect_width/2), 0)])
    .rect(side_rect_width, side_rect_length)
    # Combine all into a single closed profile
    # (rect() adds to the profile, no need to wire explicitly)
    .consolidateWires()
    # Extrude to specified depth
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
