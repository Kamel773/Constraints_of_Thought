import cadquery as cq

# Create the main cylinder
outer_radius = 0.75
height = 0.48649
cylinder = cq.Workplane('XY').circle(outer_radius).extrude(height)

# Cut the central hole
hole_diameter = 0.243243243243244
hole_radius = hole_diameter / 2
result = cylinder.faces('>Z').workplane().hole(hole_diameter)

# Export the result as STL
result.val().exportStl("MCTS_with_Const.stl")