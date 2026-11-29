import cadquery as cq

# Dimensions
length = 0.448905  # X direction (Length of block)
width = 0.75       # Y direction (Width of block)
height = 0.136861  # Extrude height (Z)

hole_length = 0.328467   # X direction (length of hole)
hole_width = 0.229927    # Y direction (width of hole)
hole_corner_radius = 0.025  # Reasonable fillet for rounded corners
hole_spacing = 0.104015     # Space between the two holes (along Y)

# Calculate Y positions for the holes (symmetrical about center)
hole_center_y_offset = (hole_width / 2.0) + (hole_spacing / 2.0)

# Build block base and extrude
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut first hole: rounded rectangle
hole1 = (
    cq.Workplane("XY")
    .center(0, hole_center_y_offset)
    .rect(hole_length, hole_width)
    .extrude(height + 1e-3)  # ensure through-cut
    .edges('|Z')
    .fillet(hole_corner_radius)
)

# Cut second hole: rounded rectangle
hole2 = (
    cq.Workplane("XY")
    .center(0, -hole_center_y_offset)
    .rect(hole_length, hole_width)
    .extrude(height + 1e-3)
    .edges('|Z')
    .fillet(hole_corner_radius)
)

# Cut holes from block
result = block.cut(hole1).cut(hole2)

# Export to STL
result.val().exportStl("MCTS.stl")