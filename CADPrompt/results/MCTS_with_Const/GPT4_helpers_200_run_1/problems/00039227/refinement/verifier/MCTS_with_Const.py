import cadquery as cq

# Cylinder parameters
cyl_diameter = 1.27949
cyl_height = 1.0  # Arbitrary height, since not specified

# Rectangle cut parameters
rect_length = 0.787604
rect_width = 0.506095

# Create the solid cylinder
result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Cut the centered rectangular hole through the cylinder from the top face
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").rect(rect_length, rect_width).cutThruAll()

result.val().exportStl("MCTS_with_Const.stl")
