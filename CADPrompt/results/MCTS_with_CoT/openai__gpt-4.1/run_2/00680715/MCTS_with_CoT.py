import cadquery as cq
outer_diameter = 1.5
height = 0.00656
thickness = 0.203459
inner_diameter = outer_diameter - 2 * thickness
result = (
    cq.Workplane('YZ')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
    .translate((-(height / 2), 0, 0))
)
result.val().exportStl("MCTS_with_CoT.stl")