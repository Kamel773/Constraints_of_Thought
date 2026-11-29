import cadquery as cq

main_length = 1.5
main_width = 0.413793
main_height = 0.031034

cutout_length = (main_length - 1.28276) / 2
cutout_width = main_width - 0.31034
fillet_radius = 0.025

result = cq.Workplane('XY').rect(main_length, main_width).extrude(main_height)

cutout_y = 0
half_main_length = main_length / 2
half_cutout_length = cutout_length / 2
cutout_offset_x = half_main_length - half_cutout_length

def cutout_profile(wp):
    profile = (
        wp.moveTo(0, 0)
        .lineTo(cutout_length, 0)
        .lineTo(cutout_length, cutout_width)
        .lineTo(0, cutout_width)
        .close()
    )
    profile = profile.edges().fillet(fillet_radius)
    return profile

# Cut out left
cutout_left = (
    result.faces('>Z')
    .workplane()
    .center(-cutout_offset_x, cutout_y)
)
cutout_left_profile = cutout_profile(cutout_left)
cutout_left = cutout_left.cutBlind(-main_height*2)

# Cut out right
cutout_right = (
    cutout_left.faces('>Z')
    .workplane()
    .center(cutout_offset_x*2, cutout_y)
)
cutout_right_profile = cutout_profile(cutout_right)
cutout_right = cutout_right.cutBlind(-main_height*2)

result = cutout_right

result.val().exportStl("MCTS_with_Const.stl")