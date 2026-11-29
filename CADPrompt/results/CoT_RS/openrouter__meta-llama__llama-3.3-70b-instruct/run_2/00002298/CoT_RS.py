from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY").rect(0.75, 0.28043).extrude(0.02045))

# Create a smaller rectangular cut-out
cutout = (cq.Workplane("XY").rect(0.318403, 0.157741).extrude(0.02045))

# Position the cut-out
cutout = cutout.translate(((0.75 - 0.318403)/2, (0.28043 - 0.157741)/2 + 0.021963, 0))
result = result - cutout

# Rotate the entire part by -90 degrees around the x-axis
result = result.rotate((1,0,0), -90)

# Adjust its position so that it is centered and aligned properly in the 3D space
result = result.translate(0,0,-0.02045/2)

# Save the output
result.val().exportStl("CoT_RS.stl")