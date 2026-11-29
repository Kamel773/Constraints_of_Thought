import cadquery as cq

# Create a new CadQuery assembly
assembly = cq.Assembly()

# Draw two rectangles
rect1 = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077)
rect2 = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077)

# Position and orient the rectangles to form an open book shape
rect1 = rect1.translate((0, -0.35, 0))
rect2 = rect2.translate((0, 0.35, 0)).rotate((0, 0, 1), (0, 0, 0), 30) # changed (0, 0, 1) to (0, 0, 0)

# Combine the two rectangles into a single object
book = rect1.union(rect2)

# Save the object as an STL file
result = book.val().exportStl('CoT_RS.stl')