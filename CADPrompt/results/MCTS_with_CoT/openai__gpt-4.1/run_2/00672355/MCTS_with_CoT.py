import cadquery as cq
# Step 1: Draw base circle (diameter 0.95 units)
result = cq.Workplane('XY').circle(0.95 / 2).extrude(0.475)
# Step 2: On the cylinder's top face, center a thin rectangle (width 0.76, length 0.7, height 0.0275)
rect_width = 0.76
rect_length = 0.7
rect_height = 0.0275
extrude_height = 0.2375
result = result.faces('>Z').workplane(centerOption='CenterOfMass').rect(rect_width, rect_length).extrude(extrude_height)
result.val().exportStl("MCTS_with_CoT.stl")