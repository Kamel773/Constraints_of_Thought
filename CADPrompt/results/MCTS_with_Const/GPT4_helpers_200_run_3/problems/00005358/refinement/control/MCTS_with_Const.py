import cadquery as cq
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463
# Create outer cylinder
outer = cq.Workplane("XY").circle(outer_diameter/2).extrude(height, both=False)
# Cut the hole using a through cut from the bottom face
result = outer.faces("<Z").workplane().circle(inner_diameter/2).cutThruAll()
result.val().exportStl("MCTS_with_Const.stl")