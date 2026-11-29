import cadquery as cq

# Dimensions
length = 0.75
width = 0.28043
height = 0.02045
cut_length = 0.318403
cut_width = 0.157741
cut_offset = 0.021963  # offset above width midpoint

# Create main prism
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Calculate cut-out center position (relative to origin)
# Since the box is centered in XY and bottom at Z=0:
# X (length): center = 0
# Y (width): center = 0 + cut_offset
# Z: from bottom to top, so cut starts at 0
cut_center_x = 0
cut_center_y = cut_offset
cut_center_z = height/2  # Centered vertically in the main block

# Cut the pocket
result = (
    result.faces(">Z")
    .workplane(centerOption='CenterOfMass')
    .center(cut_center_x, cut_center_y)
    .rect(cut_length, cut_width)
    .cutBlind(-height)
)

# Rotate -90 degrees around X
result = result.rotate((0,0,0), (1,0,0), -90)

# After rotation, align part so it's centered at (0,0,0)
# After rotation, Z becomes Y, and Y becomes -Z
# The prism was at Z=0..height, now it's at Y=0..height
# So, need to move -height/2 along Y to center at origin
result = result.translate((0, -height/2, 0))

# Export
result.val().exportStl("ToT.stl")