from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").polygon(3, 0.929516)

# Draw an equilateral triangle with each side measuring 0.929516 units
triangle = result

# Cut out a semicircle from the bottom corner of the triangle
semicircle_diameter = 2/3 * 0.929516
semicircle = cq.Workplane("XY").circle(semicircle_diameter/2).extrude(0.3)

# Position the semicircle at the bottom corner of the triangle
semicircle = semicircle.translate((0, -0.929516/2, 0))

# Cut the semicircle out of the triangle
triangle = triangle.extrude(0.3).cut(semicircle)

# Save the result as an STL file
triangle.val().exportStl("CoT.stl")