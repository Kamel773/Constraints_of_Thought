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

# Create the sketch
result = (cq.Workplane("XY")
   .circle(large_radius).circle(small_radius)
   .vals()
   .fillet(0.01)
   .extrude(0.243343)
)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")