import cadquery as cq

# Step 1: Create a square with length and width of 1.5 units
square = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the square to a height of 0.75 units
solid = square.extrude(0.75)

# Step 3: Export the result as an STL file
solid.val().exportStl("CoT_RS.stl")