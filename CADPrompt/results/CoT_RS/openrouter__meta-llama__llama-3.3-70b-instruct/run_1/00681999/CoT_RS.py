from cadquery import cq

# Create a large rectangle
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Create a square cutout
square_cutout = cq.Workplane("XY").rect(0.25, 0.25).translate((0.75/2 - 0.25/2, 0.5/2 - 0.25/2, 0))

# Subtract the square cutout from the rectangle
result = result.cut(square_cutout.extrude(0.25))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")