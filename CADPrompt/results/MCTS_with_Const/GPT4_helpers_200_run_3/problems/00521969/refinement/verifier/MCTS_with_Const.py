import cadquery as cq
length = 0.74999
width = 0.73843
height = 0.11078
corner_radius = 0.038
solid = cq.Workplane('XY').rect(length, width, forConstruction=False).extrude(height)
solid = solid.edges('|Z').fillet(corner_radius)
result = solid
result.val().exportStl("MCTS_with_Const.stl")