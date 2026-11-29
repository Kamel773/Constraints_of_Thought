import cadquery as cq

# Dimensions
block_length = 0.448905
block_width = 0.75
block_height = 0.136861  # Extrusion depth

hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = 0.02  # Reasonable fillet for rounded corners
hole_spacing = 0.104015  # Space BETWEEN holes (not from edge)

# Calculate x positions of the holes (center to center)
hole_y = 0  # Centered vertically
hole_centers_x = [
    -0.5 * (hole_length + hole_spacing / 2),
    0.5 * (hole_length + hole_spacing / 2)
]

# Start block and extrude first
block = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Cut out the holes (rounded rectangles)
for x in hole_centers_x:
    # Create the 2D rectangle profile at Z=0, then extrude and fillet the resulting solid
    hole = (
        cq.Workplane("XY")
        .center(x, hole_y)
        .rect(hole_length, hole_width)
        .extrude(block_height + 0.01)  # Slightly overshoot for clean through cut
        .edges('|Z')
        .fillet(hole_corner_radius)
    )
    block = block.cut(hole)

# Export to STL
block.val().exportStl("CoT.stl")
