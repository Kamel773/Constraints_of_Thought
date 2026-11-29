import cadquery as cq
rect_length = 0.848067
rect_width = 0.197368
end1_diam = 0.157782
end2_diam = 0.196626
hole_diam = 0.094737
thickness = 0.05
center1_x = -rect_length / 2
center2_x = rect_length / 2
sk = (
    cq.Workplane("XY")
    .moveTo(center1_x, 0)
    .circle(end1_diam / 2)
    .moveTo(center2_x, 0)
    .circle(end2_diam / 2)
    .moveTo(center1_x, rect_width / 2)
    .lineTo(center2_x, rect_width / 2)
    .lineTo(center2_x, -rect_width / 2)
    .lineTo(center1_x, -rect_width / 2)
    .close()
)
result = sk.extrude(thickness)
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(center1_x, 0), (center2_x, 0)])
    .hole(hole_diam)
)
result.val().exportStl("MCTS_with_Const.stl")
