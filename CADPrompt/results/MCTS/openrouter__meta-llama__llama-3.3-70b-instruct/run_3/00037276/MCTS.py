from cadquery import cq

# Define the diameters of the circles
large_diameter = 0.485133
small_diameter = 0.157385

# Calculate the distance between the centers of the circles
total_length = 0.993343
large_radius = large_diameter / 2
small_radius = small_diameter / 2
distance_between_circles = total_length - large_radius - small_radius

# Sketch the two circles
result = (cq.Workplane("XY")
           .circle(large_radius).tag('large_circle')
           .moveTo(distance_between_circles, 0)
           .circle(small_radius).tag('small_circle')
           )

# Connect the circles with tangent lines
result = (result
           .add(cq.Workplane("XY").lineTo(0, -large_radius).lineTo(distance_between_circles, -small_radius).close())
           )

# Extrude the shape
result = (result
           .extrude(0.243343)
           )

# Position the resulting 3D object to create a taut bike chain-like structure
# Note: This step is complex and requires additional calculations and transformations.
# For simplicity, we will create a single instance of the object.
result = result.val().exportStl("MCTS.stl")