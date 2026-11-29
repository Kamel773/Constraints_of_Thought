from cadquery import cq

cq = cq
# Step 1: Sketch a circle with a diameter of 0.059646 units to create the base of the large cylinder.
large_cylinder_base = cq.Workplane("XY").circle(0.059646 / 2).extrude(0.750036)
# Step 2: Extrude the sketched circle to a height of 0.750036 units to create the large cylinder.
large_cylinder = large_cylinder_base
# Step 3: Sketch a circle with a diameter of 0.029823 units at the bottom of the large cylinder to create the base of the smaller cylinder.
smaller_cylinder_base = cq.Workplane("XY").circle(0.029823 / 2).extrude(3.75018)
# Step 4: Extrude the smaller circle to a height of 3.75018 units to create the smaller, longer cylinder.
smaller_cylinder = smaller_cylinder_base
# Combine the large and small cylinders
result = large_cylinder.union(smaller_cylinder.translate(cq.Vector(0, 0, -3.75018)))
# Save the result as an STL file
result.val().exportStl("MCTS.stl")