from cadquery import cq

# Step 1: Sketch a thin rectangle with a length of 0.75 units and a minimal height of 0.0018 units
rect = cq.Workplane("XY").rect(0.75, 0.0018).extrude(0.84)

# Step 2: Sketch two squares on top of the rectangle
square1 = cq.Workplane("XY").moveTo(0.75/2 - 0.021/2, 0.0018).rect(0.021, 0.021).extrude(0.84)
square2 = cq.Workplane("XY").moveTo(0.75/2 - 0.0192/2, 0.0018 + 0.021).rect(0.0192, 0.0192).extrude(0.84)

# Combine the rectangle and squares into a single sketch
profile = rect.union(square1).union(square2)

# Export the result as an STL file
profile.val().exportStl("MCTS.stl")