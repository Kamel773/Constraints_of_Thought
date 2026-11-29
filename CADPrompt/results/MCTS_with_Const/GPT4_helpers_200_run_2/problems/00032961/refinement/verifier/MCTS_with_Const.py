import cadquery as cq

length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
end_radius = width / 2.0
straight_length = length - 2 * end_radius

# Create rectangle + semicircular ends as a single wire using edges
profile = (
    cq.Workplane("XY")
    .moveTo(-straight_length / 2.0, -width / 2.0)
    .hLine(straight_length)
    .radiusArc((straight_length / 2.0, width / 2.0), end_radius)
    .hLine(-straight_length)
    .radiusArc((-straight_length / 2.0, -width / 2.0), end_radius)
    .close()
)

result = profile.extrude(thickness)

hole_x = (straight_length / 2.0) + end_radius
holes = [(hole_x, 0), (-hole_x, 0)]
result = result.faces(">Z").workplane(centerOption="CenterOfMass").pushPoints(holes).hole(hole_dia)

result.val().exportStl("MCTS_with_Const.stl")