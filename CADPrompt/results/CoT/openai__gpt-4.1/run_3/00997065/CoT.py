import cadquery as cq

# Main square dimensions
square_length = 1.1056  # X direction
square_width = 1.22951  # Y direction

# Rectangle protrusion dimensions
rect_length = 1.76342  # Along X (protrude out from side)
rect_width = 0.368852   # Along Y (up and down)
rect_height = 2 * rect_width  # along Z, but the sketch is 2D so this is for the rectangle's height in the sketch plane (along Y)

# Extrude depth
extrude_depth = 0.122951

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw main square centered at origin
    .rect(square_length, square_width)
    # Draw left rectangle (centered along Y)
    .pushPoints([(-square_length/2, 0)])
    .rect(rect_length, rect_height)
    # Draw right rectangle (centered along Y)
    .pushPoints([(square_length/2, 0)])
    .rect(rect_length, rect_height)
    # Combine into a single closed profile
    .consolidateWires()
    .extrude(extrude_depth)
)

# Export to STL
result.val().exportStl("CoT.stl")