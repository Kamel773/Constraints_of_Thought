from cadquery import Assembly
from cadquery import Color
import cadquery as cq

# Draw an equilateral triangle with each side measuring 0.929516 units
triangle = cq.Workplane("XY").polygon(3, 0.929516).extrude(0.3)

# Cut out a semicircle from the bottom corner of the triangle
semicircle_diameter = 0.619677
semicircle = cq.Workplane("XY").moveTo(-0.464758, -0.404758).circle(semicircle_diameter/2).extrude(-0.3)

# Combine the triangle and semicircle
result = triangle.cut(semicircle)

# Save the result as an STL file
result.val().exportStl("ToT.stl")