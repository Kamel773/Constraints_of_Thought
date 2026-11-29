import cadquery as cq
length = 0.475652
width_base = 0.049547
width_upper = 0.198188
height = 0.317101
result = cq.Workplane("XY").rect(length, width_base).extrude(height)
result = result.faces("+Z").workplane(centerOption='CenterOfBoundBox').rect(length, width_upper).extrude(height)
result.val().exportStl("MCTS_with_Const.stl")