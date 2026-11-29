from cadquery import cq

# Define the diameters of the circles
large_diameter = 0.485133
small_diameter = 0.157385

# Calculate the radii of the circles
large_radius = large_diameter / 2
small_radius = small_diameter / 2

# Calculate the distance between the circles
total_length = 0.993343
distance_between_circles = total_length - large_radius - small_radius

# Create a new CadQuery object
result = cq.Workplane("XY").moveTo(0, 0).circle(large_radius).moveTo(distance_between_circles, 0).circle(small_radius)

# Connect the circles with two lines that are tangent to both circles
result = result.moveTo(0, large_radius).lineTo(distance_between_circles, small_radius).lineTo(0, -large_radius).lineTo(distance_between_circles, -small_radius).close()

# Extrude the shape by a width of 0.243343 units
result = result.extrude(0.243343)

# Export the result as an STL file
result.val().exportStl("ToT.stl")