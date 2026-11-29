from cadquery import cq

# Create a rectangle with a length of 0.345 units and a width of 0.0024 units
rect = cq.Workplane('XY').rect(0.345, 0.0024).extrude(0.001)

# Create a small rectangular rod at one corner of the rectangle
rod = cq.Workplane('XY').rect(0.00375, 0.75).extrude(0.0075)

# Move the rod to one corner of the rectangle and point it upwards
rod = rod.translate((0, 0, 0.001))

# Combine the rectangle and the rod
result = rect.union(rod)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")