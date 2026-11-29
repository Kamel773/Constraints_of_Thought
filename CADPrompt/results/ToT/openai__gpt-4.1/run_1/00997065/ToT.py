import cadquery as cq

# Main square dimensions
square_length = 1.1056
square_width = 1.22951

# Rectangle dimensions
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width  # 0.737704

# Extrusion depth
extrude_depth = 0.122951

# Start new Workplane centered at (0,0)
result = (
    cq.Workplane("XY")
    # Draw main square centered at origin
    .rect(square_length, square_width)
    # Left rectangle (centered on left edge, along y-axis)
    .pushPoints([(-square_length/2, 0)])
    .rect(rect_width, rect_height)
    # Right rectangle (centered on right edge, along y-axis)
    .pushPoints([(square_length/2, 0)])
    .rect(rect_width, rect_height)
    # Close the sketch and extrude
    .consolidateWires()
    .extrude(extrude_depth)
)

# Export to STL
result.val().exportStl("ToT.stl")