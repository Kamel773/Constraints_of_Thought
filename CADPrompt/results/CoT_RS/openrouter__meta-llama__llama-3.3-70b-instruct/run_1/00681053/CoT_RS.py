from cadquery import cq

# Create a new CadQuery assembly
book = cq

# Define the dimensions of the book
length = 0.46077
width = 0.75
height = 0.048077

# Draw the first rectangle
rect1 = cq.Workplane('XY').rect(length, width).extrude(height)

# Draw the second rectangle
rect2 = cq.Workplane('XY').rect(length, width).extrude(height)

# Position and orient the rectangles to form an open book
comp = cq.Compound.makeCompound([rect1.val(), rect2.val().translate(cq.Vector(0, -width/2, 0)).rotate(cq.Vector(0, 0, 0), cq.Vector(0, 1, 0), -30)])

# Export the 3D object as an STL file
comp.exportStl("CoT_RS.stl")