import cadquery as cq

# Step 1: Draw a circle with a diameter of 1.5 units on the base plane.
result = cq.Workplane("XY").circle(1.5 / 2)

# Step 2: Extrude the circle to a height of 0.381001 units to create the cylinder.
result = result.extrude(0.381001)

# Step 3: Draw a circle with a diameter of 0.060198 units at the center of the top face of the cylinder.
# Then cut through the entire height to create the hole.
result = result.faces(">Z").workplane().circle(0.060198 / 2).cutThruAll()

result.val().exportStl("MCTS_with_Const.stl")