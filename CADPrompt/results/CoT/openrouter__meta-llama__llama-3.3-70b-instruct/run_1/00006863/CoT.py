from cadquery import cq

# Create a new CadQuery assembly is not needed in this case
# Create a rectangle with the given dimensions, centered at the origin
rect = cq.Workplane("XY").rect(0.66788, 0.75).extrude(0.32847)

# Save the result to an STL file
rect.val().exportStl("CoT.stl")