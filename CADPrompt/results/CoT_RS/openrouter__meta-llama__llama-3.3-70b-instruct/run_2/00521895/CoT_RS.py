from cadquery import cq

# Create a rectangular prism
rectangular_prism = (cq.Workplane("XY").rect(1, 0.75).extrude(0.75))

# Create a hollow cylinder
hollow_cylinder = (cq.Workplane("XY").circle(0.25).extrude(0.75))

# Position the cylinder in the center of the rectangle
result = rectangular_prism - hollow_cylinder

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")