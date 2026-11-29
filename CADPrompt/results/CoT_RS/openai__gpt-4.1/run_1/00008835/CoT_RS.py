import cadquery as cq

# Step 1: Create a square with length and width of 0.02812 units
square = cq.Workplane("XY").rect(0.02812, 0.02812)

# Step 2: Extrude the square by 0.75 units
result = square.extrude(0.75)

# Step 3: Export the result to STL
result.val().exportStl("CoT_RS.stl")