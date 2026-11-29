import cadquery as cq
length = 0.74999
width = 0.73843
height = 0.11078
corner_radius = 0.038
fillet_radius = 0.038
profile = cq.Workplane("XY").rect(length, width).extrude(height)
solid = profile.edges("|Z").fillet(fillet_radius)
solid = solid.edges("<XY").fillet(corner_radius)
result = solid
result.val().exportStl("MCTS_with_Const.stl")