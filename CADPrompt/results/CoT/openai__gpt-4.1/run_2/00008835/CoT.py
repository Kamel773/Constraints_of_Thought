import cadquery as cq

# Step 1: Create a square with side length 0.02812 units
square = cq.Workplane('XY').rect(0.02812, 0.02812)

# Step 2: Extrude the square by 0.75 units
square_extruded = square.extrude(0.75)

# Step 3: Export the result as an STL file
square_extruded.val().exportStl('CoT.stl')