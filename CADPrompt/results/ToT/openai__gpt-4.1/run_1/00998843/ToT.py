import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15

top_length = 0.5
# Top block is positioned at one end, not centered
# So it will share the same length, but its width is reduced
top_width = 0.35
top_height = 0.15

hole_diameter = 0.2

# Origin is at geometric center, so we calculate extents
# The base's center is at (0,0, base_height/2)
# The top block's center is offset along Y
# Place the top block so its bottom aligns flush with one end of the base

top_block_offset_y = (base_width/2) - (top_width/2)  # From center up to top block center

total_height = base_height + top_height

# Start at origin, make base
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height)
    # Move to top face
    .faces("+Z").workplane(centerOption="CenterOfBoundBox")
    # Move to where the top block should be
    .transformed(offset=(0, top_block_offset_y, 0))
    .rect(top_length, top_width)
    .extrude(top_height)
)

# Now cut the hole through both blocks
# The hole should be centered in the upper block
hole_center_y = top_block_offset_y  # Y position relative to model center
hole_center_z = (base_height + top_height/2) - total_height/2  # Z position relative to model center

result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").center(0, hole_center_y).hole(hole_diameter, total_height)

# Center the model at its geometric center
# The base is at z = -total_height/2 + base_height/2
# The top is at z = -total_height/2 + base_height + top_height/2
# The model is already centered at (0,0,0) since we built from origin

# Export
result.val().exportStl("ToT.stl")