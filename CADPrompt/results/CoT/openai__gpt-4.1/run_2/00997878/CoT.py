import cadquery as cq

# Block dimensions
block_length = 0.448905
block_width = 0.75
block_height = 0.136861  # Extrusion depth

# Hole dimensions
hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = 0.02  # Rounded corners, adjust as needed

# Spacing
hole_spacing = 0.104015  # Space between the two holes (side to side)

# Compute centers of the holes (on X axis)
hole_center_offset = (hole_length / 2) + (hole_spacing / 2)

# Start with the block
block = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Create two hole profiles as solids and union them
hole1 = (
    cq.Workplane("XY")
    .center(-hole_center_offset, 0)
    .rect(hole_length, hole_width)
    .vertices().fillet(hole_corner_radius)
    .extrude(block_height + 0.01)
)
hole2 = (
    cq.Workplane("XY")
    .center(hole_center_offset, 0)
    .rect(hole_length, hole_width)
    .vertices().fillet(hole_corner_radius)
    .extrude(block_height + 0.01)
)
hole_profile = hole1.union(hole2)

# Cut the holes through the block
result = block.cut(hole_profile)

# Export to STL
result.val().exportStl("CoT.stl")
