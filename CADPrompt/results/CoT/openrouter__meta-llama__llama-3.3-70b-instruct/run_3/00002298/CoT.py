from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.28043).extrude(0.02045)

# Create a smaller rectangular cut-out
cut_out = cq.Workplane("XY").rect(0.318403, 0.157741).extrude(0.02045)

# Position the cut-out
result = result - cut_out.translate((0.75/2 - 0.318403/2, 0.28043/2 - 0.157741/2 + 0.021963, 0))

# Rotate the entire part by -90 degrees around the x-axis
result = result.rotate((1, 0, 0), (0, 0, 0), -90)

# Adjust the position so that it is centered and aligned properly in the 3D space
result = result.translate((0, -0.28043/2, -0.02045/2))

# Save the result as an STL file
result.val().exportStl("CoT.stl")