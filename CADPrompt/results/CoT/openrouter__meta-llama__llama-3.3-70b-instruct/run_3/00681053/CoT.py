from cadquery import cq

# Create the Workplane objects directly
rect1 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)
rect2 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Position and orient the rectangles to form an open book shape
book = rect1.union(rect2.translate((0, -0.75, 0)).rotate((0, 0, 1), 30))

# Create the spine of the book by combining the two rectangles with a single shared edge
spine = book.edges("<Z").fillet(0.01)

# Export the 3D object as an STL file
result = spine.val().exportStl("CoT.stl")