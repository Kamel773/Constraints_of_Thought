import cadquery as cq
length = 0.475652
width_base = 0.049547
width_top = 0.198188
height = 0.317101
result = cq.Workplane("XY").rect(length, width_base, centered=True).extrude(height)
result = result.faces("+Z").workplane(centerOption="CenterOfMass").rect(length, width_top, centered=True).extrude(height)
result.val().exportStl("MCTS_with_Const.stl")