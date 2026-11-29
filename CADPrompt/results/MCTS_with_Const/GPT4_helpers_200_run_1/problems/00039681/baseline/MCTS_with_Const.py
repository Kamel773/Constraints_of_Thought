import cadquery as cq
# Parameters
outer_diameter = 1.0
height1 = 0.242143
height2 = 0.321568
hole_d1 = 0.332143
hole_d2 = 0.728571
# First segment: pipe with small inner hole
gap = 0.001
result = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(hole_d1/2)
    .extrude(height1)
)
# Second segment: pipe with larger inner hole
result = (
    result
    .faces(">Z")
    .workplane()
    .circle(outer_diameter/2)
    .circle(hole_d2/2)
    .extrude(height2)
)
# Cut the smaller hole through the first segment only (from bottom up to height1)
result = (
    result
    .faces("<Z")
    .workplane()
    .hole(hole_d1, depth=height1+gap)
)
result.val().exportStl("MCTS_with_Const.stl")