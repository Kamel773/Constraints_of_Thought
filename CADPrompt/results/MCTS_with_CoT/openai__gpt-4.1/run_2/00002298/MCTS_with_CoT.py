import cadquery as cq
# Dimensions for the base prism
length = 0.75
width = 0.28043
height = 0.02045
# Dimensions for the cut-out
cut_length = 0.318403
cut_width = 0.157741
# Offset above width midpoint
cut_offset_y = 0.021963
# Create base prism
result = cq.Workplane("XY").box(length, width, height)
# Compute cut-out center position
cut_center_x = 0  # Centered along length
cut_center_y = cut_offset_y  # Offset above width midpoint
cut_center_z = 0  # Cut through entire height
# Create the cut-out
result = result.cut(
    cq.Workplane("XY")
    .transformed(offset=(cut_center_x, cut_center_y, 0))
    .box(cut_length, cut_width, height + 1e-3, centered=(True, True, True))
)
# Rotate the part by -90 degrees around the x-axis
result = result.rotate((0, 0, 0), (1, 0, 0), -90)
# Center the object in 3D space (move bottom face to Z=0)
bb = result.val().BoundingBox()
center_z = (bb.zmax + bb.zmin) / 2.0
result = result.translate((0, 0, -center_z))
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")