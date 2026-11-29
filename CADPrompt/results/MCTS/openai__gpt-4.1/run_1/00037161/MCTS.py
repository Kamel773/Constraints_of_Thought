import cadquery as cq

# Step 1: Sketch a square with 1.5 units length and width on the base plane
square = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the square sketch to a height of 0.0255 units
solid = square.extrude(0.0255)

# Step 3: Sketch a centered rectangle with dimensions 0.12 units by 0.24 units on the top face, and cut it through
result = solid.faces('>Z').workplane().rect(0.12, 0.24).cutThruAll()

# Export as STL
result.val().exportStl("MCTS.stl")