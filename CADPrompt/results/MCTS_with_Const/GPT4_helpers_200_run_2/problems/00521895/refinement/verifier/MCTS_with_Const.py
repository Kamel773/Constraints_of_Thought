import cadquery as cq
# Create the rectangular prism with correct size
base = cq.Workplane("XY").box(1, 0.75, 0.75)
# Create the hollow cylinder: outer diameter 0.5, inner diameter 0.4, height 0.75
hollow_cylinder = (
    cq.Workplane("XY")
    .circle(0.25)
    .circle(0.2)
    .extrude(0.75, both=False)
)
# Cut the hollow cylinder from the base
result = base.cut(hollow_cylinder)
result.val().exportStl("MCTS_with_Const.stl")
