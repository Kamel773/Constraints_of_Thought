from cadquery import cq

# Create a new CadQuery assembly
result = cq.Assembly()

# Create the rectangle
rect = (cq.Workplane("XY")
           .rect(0.333333, 0.066667)
           .extrude(0.083333))

# Create the cylinder
cyl = (cq.Workplane("XY")
         .circle(0.022222)
         .extrude(0.666667))

# Position the cylinder on one side of the rectangle
cyl = cyl.translate((0.333333/2 - 0.022222, 0, 0.083333))

# Add the rectangle and cylinder to the assembly
result = result.add(rect).add(cyl)

# Save the result as an STL file
result.val().exportStl("CoT.stl")