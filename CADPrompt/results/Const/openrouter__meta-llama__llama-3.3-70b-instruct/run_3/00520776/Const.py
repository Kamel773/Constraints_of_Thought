from cadquery import cq

cq = cq
# Step 1: Draw the outer circle for the cylinder
outer_circle = cq.Workplane("XY").circle(1.5 / 2)
# Step 2: Perform a positive extrusion to form the cylinder
cylinder = outer_circle.extrude(1)
# Step 3: Draw a smaller circle for the hole at the center of the outer circle
smaller_circle = cq.Workplane("XY").circle(0.060198 / 2)
# Step 4: Negatively extrude the smaller circle to create the hole through the cylinder
hole = smaller_circle.extrude(1)
result = cylinder.cut(hole)
result.val().exportStl("Const.stl")