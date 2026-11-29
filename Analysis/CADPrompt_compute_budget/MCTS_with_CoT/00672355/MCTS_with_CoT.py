import cadquery as cq
# Step 1: Draw a circle with a diameter of 0.95 units on the XY plane
cylinder = cq.Workplane('XY').circle(0.95/2)
# Step 2: Extrude the drawn circle vertically to a height of 0.475 units to form the base cylinder
cylinder = cylinder.extrude(0.475)
# Step 3: On the top face of the cylinder, center and draw a rectangle with a width of 0.76 units and a length of 0.7 units
# The rectangle's height (thickness) is 0.0275 units, but the extrusion height is 0.2375 units
rect_width = 0.76
rect_length = 0.7
rect_thickness = 0.0275  # not used in sketch, used in extrusion for thin features, but here extrusion is 0.2375 units
rect_extrude = 0.2375
# Move to the top face
result = cylinder.faces('>Z').workplane().rect(rect_width, rect_length).extrude(rect_extrude)
result.val().exportStl("MCTS_with_CoT.stl")