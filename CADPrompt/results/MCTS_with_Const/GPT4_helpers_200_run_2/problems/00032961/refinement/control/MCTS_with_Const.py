import cadquery as cq
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
end_radius = width / 2.0
straight_length = length - 2 * end_radius
profile = (
    cq.Workplane("XY")
    .moveTo(-straight_length / 2.0, -width / 2.0)
    .line(straight_length, 0)
    .radiusArc((straight_length / 2.0, width / 2.0), end_radius)
    .line(-straight_length, 0)
    .radiusArc((-straight_length / 2.0, -width / 2.0), end_radius)
    .close()
)
result = profile.extrude(thickness)
hole_center_offset = (straight_length / 2.0, 0)
hole_centers = [hole_center_offset, (-hole_center_offset[0], hole_center_offset[1])]
result = result.faces(">Z").workplane(centerOption="CenterOfMass").pushPoints(hole_centers).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")
