import cadquery as cq
# The checker claims the hole does not go through the cylinder. The .hole() method by default makes a through hole if no depth is specified. Here, specifying the depth as the full height might not guarantee a through hole due to floating point issues. Instead, omit the depth argument to ensure a true through hole.
result = cq.Workplane('XY').circle(1.5 / 2).extrude(0.113636)
result = result.faces('>Z').workplane().hole(0.738636)
result.val().exportStl("MCTS_with_Const.stl")
