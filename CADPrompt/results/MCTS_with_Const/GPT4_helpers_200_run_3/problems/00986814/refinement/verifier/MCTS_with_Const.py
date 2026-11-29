import cadquery as cq
length = 0.25
width = 0.75
height = 0.02
dia = 0.07
rad = dia / 2
cyl_height = 0.04
base = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
edge_offset = rad + 0.01
center_y = -width / 2 + edge_offset
center_spacing = dia
x1 = -center_spacing / 2
x2 = center_spacing / 2
cylinders = (
    base.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(x1, center_y), (x2, center_y)])
    .circle(rad)
    .extrude(cyl_height)
)
result = cylinders
result.val().exportStl("MCTS_with_Const.stl")
