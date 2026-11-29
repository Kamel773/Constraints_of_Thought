import cadquery as cq
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
end_radius = width / 2
rect_length = length - 2 * end_radius
main = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(rect_length, width)
    .extrude(thickness)
    .faces(">XY").edges().fillet(end_radius)
)
hole_positions = [(-rect_length/2, 0), (rect_length/2, 0)]
for pos in hole_positions:
    main = main.faces(">Z").workplane(centerOption="CenterOfBoundBox").center(pos[0], pos[1]).hole(hole_dia)
result = main
result.val().exportStl("MCTS_with_Const.stl")