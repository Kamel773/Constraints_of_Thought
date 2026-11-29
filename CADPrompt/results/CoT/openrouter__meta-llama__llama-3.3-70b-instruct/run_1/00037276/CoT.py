from cadquery import cq

# Define the diameters and total length
large_diameter = 0.485133
small_diameter = 0.157385
total_length = 0.993343

# Calculate the radii
large_radius = large_diameter / 2
small_radius = small_diameter / 2

# Calculate the distance between the circles
distance = total_length - large_radius - small_radius

# Create a new CadQuery object
obj = cq.Workplane("XY")

# Sketch the two circles
obj = obj.circle(large_radius).circle(small_radius)

# Move the second circle to the correct position
obj = obj.translate((distance, 0))

# Connect the circles with two lines that are tangent to both circles
obj = obj.threePointArc((0,0), (distance, small_radius), (distance, 0))
obj = obj.threePointArc((0,0), (distance, -small_radius), (distance, 0))

# Close the shape
obj = obj.close()

# Extrude the shape by a width of 0.243343 units
obj = obj.extrude(0.243343)

# Save the output as an STL file
obj.val().exportStl("CoT.stl")