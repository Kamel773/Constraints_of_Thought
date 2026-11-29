from cadquery import cq

cq = cq

# Step 1: Sketch a hexagon with a side length of 1.15342 units on the X-Y plane
hexagon1 = cq.Workplane("XY").polygon(6, 1.15342).extrude(0.249723)

# Step 3: Sketch a second hexagon with a side length of 0.865066 units on the X-Y plane, rotated slightly from the original hexagon
hexagon2 = cq.Workplane("XY").transformed(rotate=(0, 0, 10)).polygon(6, 0.865066).extrude(0.199778)

# Step 5: Combine hexagon1 and hexagon2
combined1 = hexagon1.union(hexagon2.translate((0, 0, 0.249723)))

# Step 6: Sketch a third hexagon with a side length of 0.576711 units on the X-Y plane, rotated slightly from the second hexagon
hexagon3 = cq.Workplane("XY").transformed(rotate=(0, 0, 20)).polygon(6, 0.576711).extrude(0.099889)

# Step 7: Combine combined1 and hexagon3
combined2 = combined1.union(hexagon3.translate((0, 0, 0.249723 + 0.199778)))

# Step 8: Sketch a triangle with an effective radius of approximately 0.228054 units
triangle = cq.Workplane("XY").transformed(rotate=(0, 0, 30)).polygon(3, 0.228054 * 2 / (3 ** 0.5)).extrude(0.079911)

# Step 9: Combine combined2 and triangle
result = combined2.union(triangle.translate((0, 0, 0.249723 + 0.199778 + 0.099889)))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")