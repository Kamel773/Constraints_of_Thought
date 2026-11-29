import cadquery as cq

# Step 1: Draw the outer circle with a diameter of 1.5 units on the XY plane at the origin
outer_circle = cq.Workplane("XY").circle(1.5 / 2)

# Step 2: Extrude the outer circle upward by 0.381001 units to create the solid cylinder
cylinder = outer_circle.extrude(0.381001)

# Step 3: Draw the inner circle (hole) with a diameter of 0.060198 units at the center of the top face
hole = cylinder.faces("+Z").workplane().circle(0.060198 / 2)

# Cut the hole through the entire height of the cylinder
result = hole.cutThruAll()

# Export the final solid as STL
result.val().exportStl("MCTS_with_CoT.stl")