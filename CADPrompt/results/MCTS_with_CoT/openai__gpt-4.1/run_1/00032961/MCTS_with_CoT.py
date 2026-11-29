import cadquery as cq

length = 1.49973
width = 0.16071
thickness = 0.05357
end_radius = width / 2
hole_diameter = 0.080357

# Start profile at rightmost point of the rectangle
profile = (
    cq.Workplane('XY')
    .moveTo(length / 2, 0)
    .radiusArc((length / 2, end_radius), end_radius)
    .radiusArc((length / 2, -end_radius), end_radius)
    .lineTo(-length / 2, -end_radius)
    .radiusArc((-length / 2, 0), end_radius)
    .radiusArc((-length / 2, end_radius), end_radius)
    .lineTo(length / 2, end_radius)
    .close()
)

solid = profile.extrude(thickness)

hole_offset = length / 2
result = solid.faces('>Z').workplane().pushPoints([
    (hole_offset, 0),
    (-hole_offset, 0)
]).hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")