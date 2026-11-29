from cadquery import cq

# Step 1: Sketch a hexagon with a side length of 1.15342 units on the X-Y plane
hexagon1 = cq.Workplane("XY").polygon(6, 1.15342)

# Step 2: Extrude the sketched hexagon to a height of 0.249723 units
base_solid = hexagon1.extrude(0.249723)

# Step 3: Sketch a second hexagon with a side length of 0.865066 units on the X-Y plane, slightly rotated relative to the base hexagon
hexagon2 = cq.Workplane("XY").transformed(rotate=(0, 0, 10)).polygon(6, 0.865066)

# Step 4: Extrude the second hexagon to a height of 0.199778 units
middle_solid = hexagon2.extrude(0.199778)

# Step 5: Sketch a third hexagon with a side length of 0.576711 units on the X-Y plane, slightly rotated relative to the second hexagon
hexagon3 = cq.Workplane("XY").transformed(rotate=(0, 0, 20)).polygon(6, 0.576711)

# Step 6: Extrude the third hexagon to a height of 0.099889 units
top_solid1 = hexagon3.extrude(0.099889)

# Step 7: Sketch a triangle with an effective radius of approximately 0.228054 units on the X-Y plane, slightly rotated relative to the third hexagon
triangle = cq.Workplane("XY").transformed(rotate=(0, 0, 30)).polygon(3, 0.228054 * 2 / (3 ** 0.5))

# Step 8: Extrude the triangle to a height of 0.079911 units
top_solid2 = triangle.extrude(0.079911)

# Combine all solids into one
result = base_solid.union(middle_solid).union(top_solid1).union(top_solid2)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")