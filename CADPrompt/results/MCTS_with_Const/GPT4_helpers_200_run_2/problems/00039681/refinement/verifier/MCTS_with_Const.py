import cadquery as cq
outer_diameter = 1.0
height1 = 0.242143
height2 = 0.321568
hole_diam1 = 0.332143
hole_diam2 = 0.728571
# Create first section with smaller hole
pipe1 = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height1)
)
# Cut the smaller through hole in the first section
pipe1 = pipe1.faces("<Z").workplane().hole(hole_diam1, height1)
# Create second section with larger hole
pipe2 = (
    pipe1
    .faces("+Z")
    .workplane()
    .circle(outer_diameter / 2)
    .extrude(height2)
)
# Cut the larger through hole in the second section (goes only through the second half)
pipe2 = (
    pipe2
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diam2, height2)
)
result = pipe2
result.val().exportStl("MCTS_with_Const.stl")
