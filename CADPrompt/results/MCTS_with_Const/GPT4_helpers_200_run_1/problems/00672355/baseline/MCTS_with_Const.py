import cadquery as cq
# Step 1: Draw a circle with a diameter of 0.95 units on the base workplane
cylinder = cq.Workplane("XY").circle(0.95 / 2).extrude(0.475)
# Step 2: On the top face, draw a centered rectangle (width=0.76, length=0.7, height=0.0275)
rect_width = 0.76
rect_length = 0.7
rect_height = 0.0275
rect_extrude = 0.2375
# Move to the top face
result = cylinder.faces("+Z").workplane().center(0, 0)
# Draw and extrude the thin rectangle
result = result.rect(rect_width, rect_length).extrude(rect_extrude)
# Combine with the cylinder
result = cylinder.union(result)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")