import cadquery as cq

# Step 1: Sketch a square with sides of 1.5 units on the XY plane
square = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the square sketch vertically to a height of 0.1125 units
solid = square.extrude(0.1125)

# Step 3: Sketch a circle with a diameter of 0.15 units at the center of the top face and cut the hole
result = solid.faces('>Z').workplane().hole(0.15)

# Export as STL
result.val().exportStl("MCTS.stl")