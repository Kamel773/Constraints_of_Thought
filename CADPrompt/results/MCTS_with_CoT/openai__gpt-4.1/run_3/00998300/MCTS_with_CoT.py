import cadquery as cq

# Dimensions in meters
vert_length = 0.036
vert_width = 0.0135
vert_height = 0.9
horiz_length = 0.24
horiz_width = 0.0135
horiz_thickness = 0.036
horiz_offset_from_top = 0.15

# Draw and extrude the vertical rectangle (upright of T)
vertical = (
    cq.Workplane("XY")
    .rect(vert_length, vert_width)
    .extrude(vert_height)
)

# Calculate the Z position for the center of the horizontal bar
horiz_center_z = vert_height - horiz_offset_from_top - horiz_thickness / 2

# Draw and extrude the horizontal rectangle (crossbar of T)
horizontal = (
    cq.Workplane("XY")
    .workplane(offset=horiz_center_z)
    .rect(horiz_length, horiz_width)
    .extrude(horiz_thickness)
)

# Combine both parts to form the T-shaped object
result = vertical.union(horizontal)

result.val().exportStl("MCTS_with_CoT.stl")