from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY")

# Draw an equilateral triangle with each side measuring 0.929516 units
triangle = result.polygon(3, 0.929516)

# Cut out a semicircle from the bottom corner of the triangle
semicircle_diameter = 0.619677
semicircle_radius = semicircle_diameter / 2
triangle = triangle.edges("<Z").fillet(semicircle_radius)

# Extrude the sketch to a height of 0.3 units
result = triangle.extrude(0.3)

# Save the output as an STL file
result.val().exportStl("ToT.stl")