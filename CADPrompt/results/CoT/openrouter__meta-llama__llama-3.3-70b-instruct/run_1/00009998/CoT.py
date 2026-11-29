from cadquery import Assembly, Workplane

cq = Workplane("XY")
# Create a new CadQuery assembly
result = Assembly()

# Create the base rectangle
rect = cq.rect(0.333333, 0.66667).extrude(0.083333)

# Create the cylinder
cyl = cq.circle(0.22222).extrude(0.666667)

# Position the cylinder on one side of the rectangle, close to the edge
# and protruding from the top surface
cyl = cyl.translate([(0.333333 -0.022222 - 0.01), -0.066667/2 + 0.022222, 0.083333])

# Add the rectangle and cylinder to the assembly
result = result.add(rect).add(cyl)

# Save the result to an STL file
result.exportStl("CoT.stl")