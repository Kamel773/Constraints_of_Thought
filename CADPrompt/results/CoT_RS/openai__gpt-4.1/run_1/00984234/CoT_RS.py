import cadquery as cq

# Dimensions
total_length = 0.982759
width = 0.124138
corner_cut_length = 0.444828
extrude_height = 0.827586
height_offset = 0.077586

# Main rectangle
main = cq.Workplane('XY').rect(total_length, width)

# Left corner cut position
corner_left = (
    cq.Workplane('XY')
    .center(-0.5 * (total_length - corner_cut_length), -0.5 * width)
    .rect(corner_cut_length, width)
    .extrude(extrude_height + 1)  # ensure full cut
)

# Right corner cut position
corner_right = (
    cq.Workplane('XY')
    .center(0.5 * (total_length - corner_cut_length), -0.5 * width)
    .rect(corner_cut_length, width)
    .extrude(extrude_height + 1)
)

# Extrude the base profile
solid = main.extrude(extrude_height)

# Cut the corners from the extruded solid
result = solid.cut(corner_left).cut(corner_right).translate((0, 0, height_offset))

# Export as STL
result.val().exportStl("CoT_RS.stl")
