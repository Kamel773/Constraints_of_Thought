from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Create a square cutout that is 0.25 units on each side
cutout = cq.Workplane("XY").rect(0.25, 0.25).extrude(0.25)

# Position the square cutout such that its top edge aligns with the center of the top edge of the rectangle,
# and it extends downward to about the center of the rectangle
cutout = cutout.translate((0.75/2 - 0.25/2, 0.5/2 - 0.25/2, 0))

# Subtract the cutout from the rectangle
result = result.cut(cutout)

# Save the result as an STL file
result.val().exportStl("CoT.stl")