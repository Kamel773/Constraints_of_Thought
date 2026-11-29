import cadquery as cq

# Dimensions
main_length = 0.982759
main_width = 0.124138
extrude_height = 0.827586
cutout_length = 0.444828
cutout_width = main_width

# Start with a rectangle
wp = cq.Workplane('XY')
main_rect = wp.rect(main_length, main_width)

# Cutout rectangles - located at bottom left and bottom right corners
# The main rectangle is centered at (0,0)
# Each cutout is at the bottom edge, left and right
# Cutouts are fully along the width (same as main), so they're at the bottom edge, left and right
cutout_left_center = (-main_length/2 + cutout_length/2, 0)
cutout_right_center = (main_length/2 - cutout_length/2, 0)

# Create the cutout rectangles as solids to subtract
cutout_profile = (
    cq.Workplane('XY')
    .pushPoints([cutout_left_center, cutout_right_center])
    .rect(cutout_length, cutout_width)
)

# Extrude the main profile
solid = main_rect.extrude(extrude_height)

# Extrude the cutouts (same height)
cutouts = cutout_profile.extrude(extrude_height)

# Subtract the cutouts from the main solid
result = solid.cut(cutouts)

# Translate: Centered in XY, move up in Z by 0.077586 units
result = result.translate((0, 0, 0.077586))

result.val().exportStl("MCTS_with_Const.stl")
