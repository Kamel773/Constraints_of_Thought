import cadquery as cq
# Parameters
rect_length = 0.848067
rect_width = 0.197368
end1_diam = 0.157782  # smaller circle
end2_diam = 0.196626  # larger circle
hole_diam = 0.094737
thickness = 0.05  # reasonable extrusion thickness
# Centers for the two ends
center1_x = -rect_length / 2
center2_x = rect_length / 2
# Start sketch
sk = (cq.Workplane("XY")
    .moveTo(center1_x, 0)
    .circle(end1_diam / 2)
    .moveTo(center2_x, 0)
    .circle(end2_diam / 2)
    # Rectangle body: draw as two lines offset from X axis by half width, connect to circles
    .moveTo(center1_x, rect_width / 2)
    .lineTo(center2_x, rect_width / 2)
    .lineTo(center2_x, -rect_width / 2)
    .lineTo(center1_x, -rect_width / 2)
    .close()
)
# Extrude the profile
result = sk.extrude(thickness)
# Cut holes through each end
result = (result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(center1_x, 0), (center2_x, 0)])
    .hole(hole_diam)
)
result.val().exportStl("MCTS_with_Const.stl")