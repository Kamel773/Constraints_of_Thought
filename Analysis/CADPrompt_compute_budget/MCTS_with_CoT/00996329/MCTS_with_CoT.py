import cadquery as cq

width = 0.333333
height = 0.083333
length = 0.75 - height
thickness = 0.083333
inner_fillet = 0.02
outer_fillet = 0.04

points = [
    (0, 0),
    (0, height),
    (width, height),
    (width, thickness + height),
    (length, thickness + height),
    (length, 0)
]

result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(thickness)
)

result = result.edges("|Z and (<X or >X or <Y or >Y)").fillet(outer_fillet)
result = result.edges("|Z and >CIRCLE").fillet(inner_fillet)

result.val().exportStl("MCTS_with_CoT.stl")