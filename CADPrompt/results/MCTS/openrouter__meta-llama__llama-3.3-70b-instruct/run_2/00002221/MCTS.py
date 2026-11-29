from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.0625 units and a width of 0.75 units to serve as the base for the first extruded rectangle.
rect1 = cq.Workplane("XY").rect(0.0625, 0.75)

# Step 2: Extrude the sketched rectangle to a height of 0.0034 units to create the first rectangular solid.
rect1_extruded = rect1.extrude(0.0034)

# Step 3: Sketch a second rectangle with the same dimensions, positioned perpendicularly to the first extruded rectangle, such that their elongated edges intersect, forming a right angle.
rect2 = cq.Workplane("XY").rect(0.0625, 0.75).translate((0, 0.75, 0))

# Step 4: Extrude the second sketched rectangle to a height of 0.0034 units to create the second rectangular solid, forming the right angle with the first extruded rectangle.
rect2_extruded = rect2.extrude(0.0034)

# Combine the two extruded rectangles into a single object
result = rect1_extruded.union(rect2_extruded)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")