import cadquery as cq
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463
# Use a more precise approach to ensure exact height and through hole
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
    .faces("<Z").workplane()
    .hole(inner_diameter, height)
)
result.val().exportStl("MCTS_with_Const.stl")
