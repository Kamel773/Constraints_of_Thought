from cadquery import cadquery as cq
from cadquery import Assembly

# Create a new CadQuery assembly
result = Assembly()

# Create a right triangular prism
triangle = (cq.Workplane("XY")
              .moveTo(0, 0)
              .lineTo(0.75, 0)
              .lineTo(0, 0.75)
              .close()
              .extrude(-0.03, combine=True))

# Center the triangle along the Y-axis
centered_triangle = triangle.translate((0, 0, 0))

# Add the centered triangle to the assembly
result = result.add(centered_triangle)

# Export the result as an STL file
result.val().exportStl("CoT_RS.stl")