from cadquery import cq
import numpy as np

# Step 1: Sketch a hexagon with a side length of 1.15342 units on the XY plane
hexagon1 = cq.Workplane("XY").polygon(6, 1.15342)

# Step 2: Extrude the sketched hexagon to a height of 0.249723 units
base = hexagon1.extrude(0.249723)

# Step 3: Sketch a second hexagon with a side length of 0.865066 units on the top face of the extruded base
hexagon2 = base.faces("<Z").workplane().rotate(10, 0, 0).polygon(6, 0.865066)

# Step 4: Extrude the second hexagon to a height of 0.199778 units
middle = hexagon2.extrude(0.199778)

# Additional steps not provided in the original list but necessary to complete the object
# Step 5: Sketch a third hexagon with a side length of 0.576711 units on the top face of the middle section
hexagon3 = middle.faces("<Z").workplane().rotate(20, 0, 0).polygon(6, 0.576711)

# Step 6: Extrude the third hexagon to a height of 0.099889 units
top_hex = hexagon3.extrude(0.099889)

# Step 7: Sketch a triangle with an effective radius of approximately 0.228054 units on the top face of the third hexagon
triangle = top_hex.faces("<Z").workplane().rotate(30, 0, 0).polygon(3, 0.228054 * 2 / np.sqrt(3))

# Step 8: Extrude the triangle to a height of 0.079911 units
final_shape = triangle.extrude(0.079911)

# Export the final shape to an STL file
final_shape.val().exportStl("MCTS.stl")