import cadquery as cq; import math
# Calculate the distance between the centers of the two circles
d = 0.993343 - (0.485133/2 + 0.157385/2)
# Sketch two circles
r1 = 0.485133 / 2
r2 = 0.157385 / 2
# Create the workplane
workplane = cq.Workplane('XY')
# Draw the two circles
c1 = workplane.circle(r1).translate((0, d/2, 0))
c2 = workplane.circle(r2).translate((0, -d/2, 0))
# Connect the circles with two tangent lines
t = workplane.moveTo(-r1, d/2).lineTo(-r2, -d/2).lineTo(r1, d/2).lineTo(r2, -d/2)
# Close the shape
s = t.close()
# Extrude the shape
result = s.extrude(0.243343)
# Export the solid as STL
result.val().exportStl("MCTS_with_CoT.stl")