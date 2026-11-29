import cadquery as cq
length = 0.25
width = 0.75
base_height = 0.02
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04
result = cq.Workplane('XY').box(length, width, base_height)
cyl_center_x = -length/2 + cyl_radius
center1 = (cyl_center_x, -cyl_radius)
center2 = (cyl_center_x, cyl_radius)
result = (
    result.faces('>Z')
    .workplane()
    .moveTo(center1[0], center1[1])
    .circle(cyl_radius)
    .moveTo(center2[0] - center1[0], center2[1] - center1[1])
    .circle(cyl_radius)
    .extrude(cyl_height)
)
result.val().exportStl("MCTS_with_Const.stl")