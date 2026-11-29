import cadquery as cq

# Dimensions for the main prism
length = 0.75
width = 0.28043
height = 0.02045

# Dimensions for the cut-out
cut_length = 0.318403
cut_width = 0.157741

# Offset for the cut-out along the width (Y axis)
offset_above_mid = 0.021963

# Calculate cut-out center coordinates
# The cut-out is centered along the length (X axis)
cut_center_x = 0  # since the main prism is centered at (0,0) in CQ by default
# For the Y axis: center + offset above midpoint
y_mid = 0  # CQ's default is centered at 0
cut_center_y = offset_above_mid

# Build the main prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut the smaller rectangle
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(cut_center_x, cut_center_y)
    .rect(cut_length, cut_width)
    .cutBlind(-height)
)

# Rotate the part -90 degrees around the x-axis (so Z becomes Y)
result = result.rotate((0, 0, 0), (1, 0, 0), -90)

# Center the part in 3D space
# After rotation, the extents are along X (length), Z (width), Y (height)
# Move so that the center of the bounding box is at (0,0,0)
bb = result.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
center_z = (bb.zmax + bb.zmin) / 2
result = result.translate((-center_x, -center_y, -center_z))

# Export to STL
result.val().exportStl("MCTS.stl")