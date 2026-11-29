import cadquery as cq

# Dimensions
length = 0.448905   # block length (x direction)
width = 0.75        # block width (y direction)
depth = 0.136861    # block height (z direction)
hole_length = 0.328467   # hole length (x direction)
hole_width = 0.229927    # hole width (y direction)
hole_corner_radius = 0.02 # rounded corner radius for holes
hole_spacing = 0.104015  # space between holes (y direction)

# Calculate positions for holes (centered on block)
hole_center_y = (hole_width / 2) + (hole_spacing / 2)
hole_positions = [hole_center_y, -hole_center_y]

# Start building the block
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(depth)
)

# Cut the two symmetrical holes
for y_offset in hole_positions:
    # Create the hole shape with rounded corners as a solid, then cut it
    hole = (
        cq.Workplane("XY")
        .center(0, y_offset)
        .rect(hole_length, hole_width)
        .extrude(depth + 0.01)  # extrude through, a bit more than block depth
        .edges().fillet(hole_corner_radius)
    )
    block = block.cut(hole)

# Export as STL
block.val().exportStl("CoT_RS.stl")
