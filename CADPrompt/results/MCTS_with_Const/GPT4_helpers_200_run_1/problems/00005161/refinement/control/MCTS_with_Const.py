import cadquery as cq
base_dia = 0.38527
base_height = 0.256849
upper_dia = 0.256849
upper_height = 0.493151
result = cq.Workplane('XY').circle(base_dia/2).extrude(base_height)
result = result.union(
    cq.Workplane('XY').circle(upper_dia/2).extrude(upper_height).translate((0, 0, -upper_height))
)
result.val().exportStl("MCTS_with_Const.stl")