import cadquery as cq
# Create the main cylinder
result = cq.Workplane("XY").cylinder(height=0.48649, radius=0.75)
# Cut the central hole
hole_radius = 0.243243243243244 / 2
result = result.faces("<Z").workplane().hole(0.243243243243244, depth=0.48649)
result.val().exportStl("MCTS_with_Const.stl")