import cadquery as cq

# Step 1: Create a square with length and width of 0.02812 units
square = cq.Workplane('XY').rect(0.02812, 0.02812)

# Step 2: Extrude the square by 0.75 units
solid = square.extrude(0.75)

# Step 3: Export the solid as an STL file
solid.val().exportStl('CoT.stl')