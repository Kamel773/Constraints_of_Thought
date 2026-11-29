import cadquery as cq

length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357

end_radius = width / 2
rect_length = length - 2 * end_radius

hole_offset = rect_length / 2
hole_centers = [(-hole_offset, 0), (hole_offset, 0)]

profile = (
    cq.Workplane("XY")
    .moveTo(-rect_length/2, -end_radius)
    .line(rect_length, 0)
    .radiusArc((rect_length/2 + end_radius, 0), end_radius)
    .line(-rect_length, 0)
    .radiusArc((-rect_length/2 - end_radius, 0), end_radius)
    .close()
)

result = profile.extrude(thickness)

for center in hole_centers:
    result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").center(center[0], center[1]).hole(hole_dia)

result.val().exportStl("MCTS_with_Const.stl")
