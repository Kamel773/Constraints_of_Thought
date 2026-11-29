import cadquery as cq
# Create a horizontal outer cylinder (along X axis) with diameter 0.75, length 1.5
outer_cyl = cq.Workplane('YZ').circle(0.75/2).extrude(1.5, both=False)
# Cut the inner hole: horizontal cylinder (same orientation) with diameter 0.3125
result = outer_cyl.cut(
    cq.Workplane('YZ').circle(0.3125/2).extrude(1.5, both=False)
)
result.val().exportStl("MCTS_with_Const.stl")