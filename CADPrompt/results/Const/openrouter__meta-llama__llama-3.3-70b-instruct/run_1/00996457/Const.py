from cadquery import cq

# Define the parameters
radius = 0.489821
small_radius = 0.319623
offset = 0.260308
height = 0.006808

# Create a sketch of two overlapping circles
result = (cq.Workplane("XY")
           .circle(radius).translate((offset/2, 0))
           .circle(radius).translate((-offset/2, 0))
           .union()
           # Create two smaller overlapping circles
           .circle(small_radius).translate((offset/2, 0))
           .circle(small_radius).translate((-offset/2, 0))
           # Combine the smaller circles
           .union()
           # Subtract the smaller circles from the larger circles
           .subtract(cq.Workplane("XY").circle(small_radius).translate((offset/2, 0)).union(cq.Workplane("XY")).circle(small_radius).translate((-offset/2, 0)))
           # Extrude the resulting 2D shape
           .extrude(height))

# Save the result as an STL file
result.val().exportStl("Const.stl")