import cadquery as cq
length = 1.5
width = 0.52105
height = 0.15789
semicircle_diameter = 1.701232
prism = cq.Workplane("XY").box(length, width, height)
center_x = 0
center_y = -width/2
center_z = 0
profile = (
    cq.Workplane("YZ")
    .transformed(offset=(center_x, center_y, center_z))
    .moveTo(0, 0)
    .radiusArc((semicircle_diameter/2, 0), semicircle_diameter/2)
    .radiusArc((0, 0), semicircle_diameter/2)
    .close()
)
cut_length = height + 0.2
cut = profile.extrude(cut_length, both=True)
result = prism.cut(cut)
result.val().exportStl("MCTS_with_Const.stl")
