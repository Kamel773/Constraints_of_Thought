import cadquery as cq

# Step 1: Create a square face of 1.5 x 1.5 units
square = cq.Workplane('XY').rect(1.5, 1.5)

# Step 2: Extrude the square to a height of 0.75 units
result = square.extrude(0.75)

# Step 3: Export the result to an STL file
result.val().exportStl('CoT.stl')