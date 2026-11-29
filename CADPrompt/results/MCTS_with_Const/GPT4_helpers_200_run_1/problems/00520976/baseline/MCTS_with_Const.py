import cadquery as cq
# Create the base square: 0.75 x 0.75 units, extruded 0.25 units
base = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.25)
# The top face is at Z=0.25. The base extends from X=[-0.375,0.375], Y=[-0.375,0.375]
# The top-right corner is at (0.375, 0.375, 0.25)
# The small square is 0.15 x 0.15 units; to have its top-right corner at (0.375, 0.375),
# its center should be at (0.375-0.15/2, 0.375-0.15/2) = (0.3, 0.3)
# Cut the small square downward (negative extrude) by 0.5 units
result = base.faces(">Z").workplane().center(0.3, 0.3).rect(0.15, 0.15).cutBlind(-0.5)
result.val().exportStl("MCTS_with_Const.stl")