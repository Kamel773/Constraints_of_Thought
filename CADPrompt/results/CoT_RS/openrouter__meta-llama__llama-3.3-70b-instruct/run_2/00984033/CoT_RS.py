from cadquery import cq

# Define the rectangle
rect = cq.Workplane('XY').rect(1.5, 17559).extrude(0.546823)

# Define the circular holes
hole_diameter = 0.301003
hole1_center = (0.446488,0.050167, 0)
hole2_center = (0.446488 + hole_diameter + 050167,0.050167, 0)
hole3_center = (0.446488 + 2 * (hole_diameter + 0.050167), 0.050167, 0)

# Cut out the circular holes
holes = [
   cq.Workplane('XY', hole1_center).circle(hole_diameter / 2).extrude(-0.546823),
   cq.Workplane('XY', hole2_center).circle(hole_diameter / 2).extrude(-0.546823),
   cq.Workplane('XY', hole3_center).circle(hole_diameter / 2).extrude(-0.546823)
]
result = rect
for hole in holes:
   result = result.cut(hole)

# Fillet the top and bottom edges
result = result.faces('>Z').fillet(0.01)
result = result.faces('<Z').fillet(0.01)

# Rotate the final part 180 degrees around the Z-axis
final_part = result.rotate((0,0,0), (0,0,1), 180)

# Save the final part as an STL file
final_part.val().exportStl('CoT_RS.stl')