from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.375)

# Create a sketch of a semi-circle on one of the longer sides of the rectangle
semi_circle = cq.Workplane("XY").circle(0.26785).extrude(-0.375)  # radius = diameter / 2= 0.5357 /2 = 0.26785

# Position the semi-circle at the center of one of the longer sides of the rectangle
semi_circle = semi_circle.translate((0.75 / 2 -0.26785, 0, 0))

# Subtract the semi-circle from the original rectangular object to create a cutout
result = result.cut(semi_circle)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")