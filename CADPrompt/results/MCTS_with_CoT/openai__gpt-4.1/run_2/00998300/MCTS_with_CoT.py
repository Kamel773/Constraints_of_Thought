import cadquery as cq

# Dimensions in meters
vert_length = 0.036
vert_width = 0.0135
vert_height = 0.9
horiz_length = 0.24
horiz_width = 0.0135
horiz_thickness = vert_length
horiz_offset_from_top = 0.15

# Vertical rectangle (main stem)
vertical = (
    cq.Workplane("XY")
    .rect(vert_length, vert_width)
    .extrude(vert_height)
)

# Calculate the Z position for the horizontal bar (crossbar)
# The crossbar's bottom sits 0.15m below the top (so Z = vert_height - horiz_offset_from_top)
# It should be centered in Y, and in X (horizontal), so that the stem passes through its midpoint
horiz_center_z = vert_height - horiz_offset_from_top + horiz_thickness / 2

horizontal = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=vert_height - horiz_offset_from_top)
    .rect(horiz_length, horiz_width)
    .extrude(horiz_thickness)
)

# The horizontal bar extrudes in +Z by horiz_thickness, but we want it to be centered on the vertical stem
# So translate it downward by horiz_thickness/2 in Z
horizontal = horizontal.translate((0, 0, -horiz_thickness / 2))

# Union the two parts
result = vertical.union(horizontal)

# Export
result.val().exportStl("MCTS_with_CoT.stl")