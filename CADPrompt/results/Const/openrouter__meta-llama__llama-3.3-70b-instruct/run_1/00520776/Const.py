from cadquery import cq

# Step 1: Draw the outer circle for the cylinder's base
outer_circle = cq.Workplane("XY").circle(1.5 / 2)

# Step 2: Perform a positive extrusion to form the cylinder
cylinder = outer_circle.extrude(0.381001)

# Step 3: Draw a smaller circle within the center of the outer circle for the hole
smaller_circle = cq.Workplane("XY").circle(0.060198 / 2)

# Step 4: Negatively extrude the smaller circle to create the hole through the cylinder
cylinder_with_hole = cylinder.cut(smaller_circle.extrude(0.381001))

cylinder_with_hole.val().exportStl("Const.stl")