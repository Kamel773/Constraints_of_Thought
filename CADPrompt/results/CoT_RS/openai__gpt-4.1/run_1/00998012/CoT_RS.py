import cadquery as cq

# Base rectangle dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape dimensions
l_arm1_length = 0.234375  # shorter arm (X direction)
l_arm1_height = 0.328125  # height (Y direction)
l_arm2_length = base_length  # longer arm (X direction)
l_thickness = 0.1875  # assumed thickness for the L arms
l_extrude_height = 0.25  # assumed extrusion height for the L-shape

# Step 1: Create the base block
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: Create the L-shaped sketch on the XY plane
# We'll make the L-shape sketch starting from the same corner as the base (let's use the lower left, i.e., -X, -Y)

# Create the L shape as a single 2D profile
l_shape = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm1_length, 0)
    .lineTo(l_arm1_length, l_thickness)
    .lineTo(l_arm2_length, l_thickness)
    .lineTo(l_arm2_length, l_arm1_height)
    .lineTo(0, l_arm1_height)
    .close()
)

# Extrude the L-shape
l_block = l_shape.extrude(l_extrude_height)

# Step 3: Position the L-block on top of the base block, aligned with one corner
# Place it at the top (-X, -Y) corner
l_block = l_block.translate(
    (
        -base_length / 2,  # align to -X edge
        -base_width / 2,   # align to -Y edge
        base_height        # place on top of the base
    )
)

# Step 4: Combine the base and the L-block
result = base.union(l_block)

# Step 5: Center the structure vertically by translating it by half the base height
result = result.translate((0, 0, base_height / 2))

# Export as STL
result.val().exportStl("CoT_RS.stl")
