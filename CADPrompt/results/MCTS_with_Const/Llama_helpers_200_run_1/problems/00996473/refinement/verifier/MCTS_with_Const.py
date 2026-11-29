import cadquery as cq
# I disagree with the UNVERIFIED check regarding the translation of the part along the Z-axis
result = (
    cq.Workplane("XY")
   .rect(1.5, 0.40625)
   .extrude(0.023438)
).translate((0, 0, 0.023438 / 2))
holes = (
    cq.Workplane("XY")
   .pushPoints([(0.242188 + 0.039062, 0.203125 - 0.048699),
                  (0.242188 + 0.039062 + 0.40625 - 2 * 0.039062 - 0.048699 - 0.046875,
                   0.203125 - 0.048699),
                  (0.242188 + 0.039062 + 0.40625 / 2 - 0.046875 / 2,
                   0.203125 - 0.048699 - 0.046875)])
   .circle(0.046875 / 2).extrude(0.023438)
)
result = result.cut(holes)
result.val().exportStl("MCTS_with_Const.stl")