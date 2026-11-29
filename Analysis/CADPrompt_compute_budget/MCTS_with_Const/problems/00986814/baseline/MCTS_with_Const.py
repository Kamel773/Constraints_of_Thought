import cadquery as cq

rect_length = 0.25
rect_width = 0.75
rect_height = 0.02
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04

base = cq.Workplane('XY').box(rect_length, rect_width, rect_height)

cylinder1_x = -cyl_radius
cylinder2_x = cyl_radius
cyl_y = -(rect_width / 2) + cyl_radius + 0.01
cyl_z = rect_height / 2

with_cylinders = (
    base.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([(cylinder1_x, cyl_y), (cylinder2_x, cyl_y)])
    .circle(cyl_radius)
    .extrude(cyl_height)
)

result = with_cylinders
result.val().exportStl("MCTS_with_Const.stl")