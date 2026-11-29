import cadquery as cq

# Base rectangle dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape dimensions
l_arm1_length = 0.234375  # shorter arm
l_arm1_height = 0.328125  # vertical thickness of the L
l_arm2_length = base_length  # longer arm, matching the base
l_thickness = l_arm1_height  # thickness of the L arms
l_height = 0.234375  # extrusion height of the L on top (can be adjusted if needed)

# Create base block
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Create the L-shape as a wire on the XY plane
# The L will be placed at one corner of the base, say the (-X, -Y) corner
# We'll sketch the L shape as a closed profile

l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm1_length, 0)
    .lineTo(l_arm1_length, l_thickness)
    .lineTo(l_arm2_length, l_thickness)
    .lineTo(l_arm2_length, l_thickness + l_arm1_height)
    .lineTo(0, l_thickness + l_arm1_height)
    .close()
)

# Extrude the L-shape
l_extrude_height = l_thickness  # vertical extrusion height for the L
l_shape = l_profile.extrude(l_extrude_height)

# Position the L-shape on top of the base, aligned at (-X, -Y) corner
# First, translate the L-shape to the base's top (-X, -Y) corner
l_shape = l_shape.translate((
    -base_length / 2,
    -base_width / 2,
    base_height
))

# Combine the base and the L-shape
result = base.union(l_shape)

# Vertically center the entire structure by translating up by half base_height
result = result.translate((0, 0, base_height / 2))

# Export to STL
result.val().exportStl("CoT.stl")