import cadquery as cq
# Create the base cylinder with diameter 0.681818 and height 0.681818
base_cyl = cq.Workplane("XY").circle(0.681818 / 2).extrude(0.681818)
# On top face, create a larger circle (diameter 1.5) and extrude upward by 0.252273
result = base_cyl.faces("+Z").workplane().circle(1.5 / 2).extrude(0.252273)
result.val().exportStl("MCTS_with_Const.stl")