import cadquery as cq

# Base rectangle dimensions
length = 0.9375
width = 1.5
height = 0.375

# L-shape arm dimensions
l_arm_length = 0.234375
l_arm_height = 0.328125
l_long_arm = length  # 0.9375
l_thickness = l_arm_length
l_height = l_arm_height

# Create the base block
base = cq.Workplane("XY").box(length, width, height)

# Create the L-shape sketch on top of the base
# The reference corner is (-length/2, -width/2, height/2)
# We'll draw the L-shape starting from this corner
l_shape = (
    cq.Workplane("XY")
    .workplane(offset=height/2)
    .moveTo(-length/2, -width/2)
    .rect(l_thickness, l_height, False)
    .rect(l_long_arm, l_thickness, False)
    .combine()  # Merge the two rectangles
    .extrude(l_height)
)

# Fuse the L with the base
result = base.union(l_shape)

# Center the object vertically by translating -height/2 in Z
result = result.translate((0, 0, -height/2))

# Export as STL
result.val().exportStl("ToT.stl")