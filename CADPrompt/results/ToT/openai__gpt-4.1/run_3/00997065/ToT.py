import cadquery as cq

# Main square dimensions
square_len = 1.1056
square_wid = 1.22951

# Side rectangle dimensions
rect_len = 1.76342
rect_wid = 0.368852
rect_height = 2 * rect_wid  # 0.737704

# Extrusion depth
extrude_depth = 0.122951

# Start a workplane at (0,0)
wp = cq.Workplane("XY")

# Draw main square, centered at (0,0)
main_square = wp.rect(square_len, square_wid)

# Calculate rectangle center positions
# Along X: left edge (-(square_len/2 + rect_len/2)), right edge: (square_len/2 + rect_len/2)
rect_x_offset = square_len/2 + rect_len/2

# Both rectangles are centered along Y (horizontal centerline)
rect_y = 0

# Add left rectangle
main_square = main_square.rect(rect_len, rect_height).translate((-rect_x_offset, rect_y, 0))
# Add right rectangle
main_square = main_square.rect(rect_len, rect_height).translate((rect_x_offset, rect_y, 0))

# Combine all profiles into a single wire (makeWire=True)
profile = (
    cq.Workplane("XY")
    .rect(square_len, square_wid)
    .pushPoints([(-rect_x_offset, 0), (rect_x_offset, 0)])
    .rect(rect_len, rect_height)
)

# Extrude the closed profile
result = profile.extrude(extrude_depth)

# Export to STL
result.val().exportStl("ToT.stl")