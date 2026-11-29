import cadquery as cq
outer_diameter = 1.0
height1 = 0.242143
height2 = 0.321568
hole_diam1 = 0.332143
hole_diam2 = 0.728571
pipe1 = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(hole_diam1 / 2)
    .extrude(height1)
)
pipe2 = (
    pipe1
    .faces("+Z")
    .workplane()
    .circle(outer_diameter / 2)
    .circle(hole_diam2 / 2)
    .extrude(height2)
)
result = pipe2
result.val().exportStl("MCTS_with_Const.stl")