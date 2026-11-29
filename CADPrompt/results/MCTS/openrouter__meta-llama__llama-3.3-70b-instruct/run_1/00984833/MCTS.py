from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.475652 units and a width of 0.049547 units on the X-Y plane.
rect1 = cq.Workplane("XY").rect(0.475652, 0.049547)

# Step 2: Extrude the sketched rectangle to a height of 0.317101 units to create the base tier of the object.
base_tier = rect1.extrude(0.317101)

# Step 3: Sketch a second rectangle with a length of 0.475652 units and a width of 0.198188 units on the X-Y plane, centered at the same position as the original rectangle.
rect2 = cq.Workplane("XY").rect(0.475652, 0.198188)

# Step 4: Extrude the second sketched rectangle to a height of 0.317101 units to create the top tier of the object.
top_tier = rect2.extrude(0.317101)

# Combine the two tiers
result = base_tier.union(top_tier)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")