import cadquery as cq

# Step 1: Create a square sketch with 0.25 unit sides
square = cq.Workplane('XY').rect(0.25, 0.25)

# Step 2: Extrude the square sketch to a length of 0.5 units
solid = square.extrude(0.5)

# Step 3: Export the result as an STL file
solid.val().exportStl("CoT.stl")