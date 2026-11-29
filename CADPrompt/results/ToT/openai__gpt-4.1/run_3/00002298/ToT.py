import cadquery as cq

# Dimensions
length = 0.75
width = 0.28043
height = 0.02045
cut_length = 0.318403
cut_width = 0.157741
cut_offset = 0.021963  # Offset above width midpoint

# Create base prism
part = cq.Workplane("XY").box(length, width, height)

# Calculate cut-out position (centered in length, offset in width, through full height)
cut_center_x = 0  # centered along length
cut_center_y = cut_offset  # offset above the width midpoint
cut_center_z = 0  # through the whole height

# Cut the smaller rectangle
part = part.cut(
    cq.Workplane("XY")
    .transformed(offset=(cut_center_x, cut_center_y, 0))
    .box(cut_length, cut_width, height + 0.001)  # slightly larger to ensure through cut
)

# Rotate -90 degrees about X-axis
part = part.rotate((0, 0, 0), (1, 0, 0), -90)

# Center in 3D space (optional: move so base is at z=0)
# After rotation, height becomes Y, width becomes Z, length stays X
# Move so that the part is centered at origin (optional, as box is already centered)

part = part.translate((0, 0, 0))

# Export STL
part.val().exportStl("ToT.stl")