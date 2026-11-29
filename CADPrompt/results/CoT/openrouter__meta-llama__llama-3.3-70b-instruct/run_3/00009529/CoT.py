from cadquery import cq

# Create the main rectangle
rect = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)

# Create the square on the right
square_right = cq.Workplane("XY").translate((0.75, -0.27551, 0)).rect(0.438776, 0.438776).extrude(0.280162)

# Create the square on the left
square_left = cq.Workplane("XY").translate((-0.75, -0.11001, 0)).rect(0.331633, 0.331633).extrude(0.127551)

# Combine the shapes
result = rect.union(square_right).union(square_left)

# Export the result to an STL file
result.val().exportStl("CoT.stl")