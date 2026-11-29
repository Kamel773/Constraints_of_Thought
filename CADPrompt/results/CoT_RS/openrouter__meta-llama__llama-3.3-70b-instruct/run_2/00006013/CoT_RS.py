from cadquery import cq

# Create a rectangle with a length of 0.42 units and a width of 0.75 units
result = cq.Workplane("XY").rect(0.42, 0.75)

# Extrude the rectangle by 0.015 units
result = result.extrude(0.015)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")