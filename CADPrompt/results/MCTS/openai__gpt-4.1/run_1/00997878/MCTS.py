import cadquery as cq

# Dimensions
block_length = 0.448905  # X direction
block_width = 0.75       # Y direction
block_height = 0.136861  # Z direction

hole_length = 0.328467   # X direction
hole_width = 0.229927    # Y direction
hole_corner_radius = 0.025  # Fillet for cinderblock holes

hole_spacing = 0.104015  # Space between holes (along Y)

# Calculate positions for the two holes
hole_total_width = 2 * hole_width + hole_spacing
hole_center_offset_y = (hole_width + hole_spacing) / 2
hole_center_x = 0

# Build the base solid
block = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Create the two holes as blocks, fillet their vertical edges, and cut from the base
hole1 = (
    cq.Workplane("XY")
    .center(hole_center_x, +hole_center_offset_y)
    .rect(hole_length, hole_width)
    .extrude(block_height + 0.01)
    .edges("|Z").fillet(hole_corner_radius)
)
hole2 = (
    cq.Workplane("XY")
    .center(hole_center_x, -hole_center_offset_y)
    .rect(hole_length, hole_width)
    .extrude(block_height + 0.01)
    .edges("|Z").fillet(hole_corner_radius)
)

# Cut holes from the block
cinder_block = block.cut(hole1).cut(hole2)

# Export the result as STL
cinder_block.val().exportStl("MCTS.stl")