import cadquery as cq

base_length = 0.3
top_length = 0.225
height = 0.1875
extrude_length = 0.75
fillet_radius = 0.01

base_x1 = -base_length / 2
base_x2 = base_length / 2
top_x1 = -top_length / 2
top_x2 = top_length / 2

base_y = -height / 2
top_y = height / 2

trapezium = (
    cq.Workplane("XY")
    .moveTo(base_x1, base_y)
    .lineTo(base_x2, base_y)
    .lineTo(top_x2, top_y)
    .lineTo(top_x1, top_y)
    .close()
)

prism = trapezium.extrude(extrude_length)

prism = prism.edges("|Z").fillet(fillet_radius)

prism.val().exportStl("MCTS_with_CoT.stl")