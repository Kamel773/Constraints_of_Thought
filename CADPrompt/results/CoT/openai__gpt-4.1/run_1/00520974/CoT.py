import cadquery as cq

# Step 1: Create a 2D square with side 0.25 units on the XY plane
square = cq.Workplane('XY').rect(0.25, 0.25)

# Step 2: Extrude the square to a length of 0.5 units
cube = square.extrude(0.5)

# Step 3: Export the result as an STL file
cube.val().exportStl("CoT.stl")