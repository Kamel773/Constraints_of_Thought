import cadquery as cq
length = 0.982759
width = 0.124138
extrude_height = 0.827586
cut_length = 0.444828
cut_width = width
def make_profile():
    wp = cq.Workplane("XY")
    main_rect = wp.rect(length, width).extrude(extrude_height)
    # Position the left and right cut rectangles, extrude them as solids for cutting
    left_cut = cq.Workplane("XY").rect(cut_length, cut_width).extrude(extrude_height).translate((-(length/2 - cut_length/2), -width/2 + cut_width/2, 0))
    right_cut = cq.Workplane("XY").rect(cut_length, cut_width).extrude(extrude_height).translate(((length/2 - cut_length/2), -width/2 + cut_width/2, 0))
    # Combine cuts as solids
    cuts = left_cut.union(right_cut)
    profile = main_rect.cut(cuts)
    return profile
result = make_profile().translate((0, 0, 0.077586))
result.val().exportStl("MCTS_with_Const.stl")