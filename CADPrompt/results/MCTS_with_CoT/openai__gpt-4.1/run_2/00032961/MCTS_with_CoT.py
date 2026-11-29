import cadquery as cq
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
radius = width / 2
profile = (
    cq.Workplane("XY")
    .rect(length - 2 * radius, width)
    .center(-(length / 2 - radius), 0)
    .circle(radius)
    .center(length - 2 * radius, 0)
    .circle(radius)
)
solid = profile.extrude(thickness)
hole_offset = (length / 2) - radius
hole_y = 0
solid = (
    solid.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(-hole_offset, hole_y), (hole_offset, hole_y)])
    .hole(hole_dia)
)
solid.val().exportStl("MCTS_with_CoT.stl")