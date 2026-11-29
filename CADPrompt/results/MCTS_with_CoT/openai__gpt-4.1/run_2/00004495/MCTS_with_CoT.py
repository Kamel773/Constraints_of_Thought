import cadquery as cq
outer_diameter = 0.85714
inner_diameter = 0.535714
height = 0.75
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(inner_diameter)
)
result.val().exportStl("MCTS_with_CoT.stl")