from cadquery import Assembly, Color, cq

# Create a new assembly
assy = Assembly()

# Draw the first rectangle
book_page1 = (cq.Workplane("XY")
                 .rect(0.46077, 0.75)
                 .extrude(0.048077)
                 )

# Draw the second rectangle
book_page2 = (cq.Workplane("XY")
                 .rect(0.46077, 0.75)
                 .extrude(0.048077)
                 )

# Rotate the second rectangle to create an obtuse angle
book_page2 = book_page2.rotate((0,0,1), (0,0,0), 120)

# Translate the second rectangle to connect with the first rectangle
book_page2 = book_page2.translate((0.46077, 0, 0))

# Combine the two rectangles into a single object
book = book_page1.union(book_page2)

# Save the object as an STL file
book.val().exportStl("ToT.stl")