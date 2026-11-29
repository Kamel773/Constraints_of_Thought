from cadquery import cq

# Create a new CadQuery object
triangle = cq.Workplane("XY").polygon(3, 0.929516).extrude(0.3)

# Draw a sketch of a semicircle
semicircle_diameter = 0.619677
semicircle = cq.Workplane("XY").moveTo(-0.464758, -0.404291).circle(semicircle_diameter/2).extrude(0.3)

# Cut out the semicircle from the triangle
result = triangle.cut(semicircle)

# Save the output with .val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")