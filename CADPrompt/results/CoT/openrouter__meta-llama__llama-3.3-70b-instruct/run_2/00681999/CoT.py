from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Create a large rectangle with a height of 0.5 units and a width of 0.75 units
rect = result.rect(0.75, 0.5)

# Create a square cutout that is 0.25 units on each side
cutout = cq.Workplane('XY').rect(0.25, 0.25)

# Position the square cutout such that its top edge aligns with the center of the top edge of the rectangle,
# and it extends downward to about the center of the rectangle
cutout = cutout.translate((0.75/2 -0.25/2, 0.5/2-0.25/2))

# Extrude the rectangle to form a 3D object with a depth of 0.25 units
rect = rect.extrude(0.25)

# Extrude the cutout to form a 3D object with a depth of 0.25 units
cutout = cutout.extrude(0.25)

# Subtract the cutout from the rectangle
result = rect.cut(cutout.val())

# Save the result to an STL file
result.val().exportStl("CoT.stl")