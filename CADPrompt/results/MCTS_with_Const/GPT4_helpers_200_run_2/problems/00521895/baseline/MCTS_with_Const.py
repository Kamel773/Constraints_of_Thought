import cadquery as cq
# Create the rectangular prism
base = cq.Workplane("XY").box(1, 0.75, 0.75)
# Create the hollow cylinder at the center
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(0.25)
    .circle(0.2)
    .extrude(0.75)
)
# Combine the hollow cylinder with the base using a cut
result = base.cut(cylinder)
result.val().exportStl("MCTS_with_Const.stl")