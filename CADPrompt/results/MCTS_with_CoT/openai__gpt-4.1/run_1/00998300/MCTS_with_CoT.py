import cadquery as cq
# Parameters
vert_length = 0.9
vert_width = 0.036
vert_depth = 0.0135
horiz_length = 0.24
horiz_width = 0.0135
horiz_depth = 0.036
horiz_from_top = 0.15
# Create vertical rectangle (main body)
vertical = (
    cq.Workplane("XY")
    .rect(vert_width, vert_depth)
    .extrude(vert_length)
)
# Calculate Y position for the horizontal rectangle's bottom edge
horiz_z = vert_length - horiz_from_top - horiz_width / 2
# Center horizontal rectangle horizontally, place its center at horiz_z in Z
horizontal = (
    cq.Workplane("XY")
    .workplane(offset=horiz_z)
    .rect(horiz_length, horiz_width)
    .extrude(horiz_depth)
)
# Move the horizontal part so that it is centered with the vertical body in Y
horizontal = horizontal.translate((0, 0, 0))
# Combine both parts
result = vertical.union(horizontal)
result.val().exportStl("MCTS_with_CoT.stl")