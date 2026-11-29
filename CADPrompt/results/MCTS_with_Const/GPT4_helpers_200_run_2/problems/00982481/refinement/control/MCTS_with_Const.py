import cadquery as cq
base_cyl = cq.Workplane("XY").circle(0.681818 / 2).extrude(0.681818)
result = base_cyl.faces("+Z").workplane().circle(1.5 / 2).extrude(0.252273)
result.val().exportStl("MCTS_with_Const.stl")