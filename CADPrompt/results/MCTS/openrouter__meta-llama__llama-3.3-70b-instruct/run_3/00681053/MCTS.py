from cadquery import cq

# Step 1: Sketch two rectangles
rect1 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)
rect2 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 2: Position and orient the rectangles to form an obtuse angle
rect1 = rect1.translate((0, 0.35, 0)).rotate((0, 0, 0), (0, 0, 1), 30)
rect2 = rect2.translate((0.21, -0.35, 0)).rotate((0, 0, 0), (0, 0, 1), -30)

# Step 3: Combine the rectangles and extrude to form the open book shape
book = rect1.union(rect2)

# Export the result as an STL file
book.val().exportStl("MCTS.stl")