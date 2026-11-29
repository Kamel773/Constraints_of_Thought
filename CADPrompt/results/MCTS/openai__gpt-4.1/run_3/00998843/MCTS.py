import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Calculate offsets for centering
center_shift_y = 0.175
center_shift_z = 0.15

# Start base block
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Add upper tier (aligned at one end, i.e., along Y minus, at bottom of base)
# The upper tier should be placed so that its bottom face is at Z = base_height, and its Y position is such that
# its lower edge matches the base's lower edge (Y = -base_width/2)
upper_tier_y_offset = -base_width/2 + upper_width/2

# Instead of .faces("+Z").workplane(centerOption="CenterOfBoundBox"),
# Use .workplane(offset=base_height) to create coplanar workplane above the base block
result = (
    result
    .workplane(offset=base_height)
    .transformed(offset=(0, upper_tier_y_offset, 0))
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Cut the hole through the center of the upper tier (both blocks)
# Use .workplane(offset=base_height), then offset by upper_tier_y_offset in Y
hole_depth = base_height + upper_height
result = (
    result
    .workplane(offset=base_height)
    .transformed(offset=(0, upper_tier_y_offset, 0))
    .hole(hole_diameter, hole_depth)
)

# Center the model's geometric center at the origin
result = result.translate((0, -center_shift_y, -center_shift_z))

# Export as STL
result.val().exportStl("MCTS.stl")