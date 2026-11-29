from cadquery import cq

# Define the diameters of the circles
large_diameter = 0.485133
small_diameter = 0.157385

# Calculate the radii of the circles
large_radius = large_diameter / 2
small_radius = small_diameter / 2

# Calculate the distance between the centers of the circles
distance = 0.993343 - large_radius - small_radius

# Create a new CadQuery object
obj = cq.Workplane("XY")

# Sketch the two circles
obj = obj.circle(large_radius).circle(small_radius, (distance, 0))

# Connect the circles with a wire
obj = obj.wire()

# Create a new CadQuery object for the lines
line_obj = cq.Workplane("XY").moveTo(-large_radius, -large_radius)

# Sketch the lines tangent to both circles
line_obj = line_obj.lineTo(-large_radius, large_radius)
line_obj = line_obj.lineTo(-large_radius + distance, -small_radius)
line_obj = line_obj.lineTo(-large_radius + distance, small_radius)
line_obj = line_obj.close()

# Combine the circles and lines
obj = obj.union(line_obj.wire())

# Extrude the shape by a width of 0.243343 units
obj = obj.extrude(0.243343)

# Export the object to an STL file
obj.val().exportStl("MCTS.stl")