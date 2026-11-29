import cadquery as cq
outer_diameter = 1.0
hole_diam_1 = 0.332143
hole_diam_2 = 0.728571
height_1 = 0.242143
height_2 = 0.321568
pipe1 = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(hole_diam_1 / 2)
    .extrude(height_1)
)
pipe2 = (
    pipe1
    .faces('>Z')
    .workplane()
    .circle(outer_diameter / 2)
    .circle(hole_diam_2 / 2)
    .extrude(height_2)
)
pipe2.val().exportStl("MCTS_with_CoT.stl")