import cadquery as cq

outer_radius = 0.75
height = 0.48649
hole_diameter = 0.243243243243244
hole_radius = hole_diameter / 2

# Create the main cylinder
cylinder = cq.Workplane('XY').circle(outer_radius).extrude(height)

# Cut the central hole by subtracting a cylinder
hole = cq.Workplane('XY').circle(hole_radius).extrude(height)
result = cylinder.cut(hole)

result.val().exportStl("MCTS_with_Const.stl")
