from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.49973 units and a width of 0.16071 units
result = cq.Workplane("XY").rect(1.49973, 0.16071)

# Step 2: Extrude the rectangle by 0.05357 units
result = result.extrude(0.05357)

# Step 3: Add semi-circular ends to the extruded rectangle
result = result.edges("><").fillet(0.080357)

# Step 4: Create two holes with a diameter of 0.080357 units, positioning each hole near the center of one of the semi-circular ends of the extruded plate.
result = result.faces("+Z").fillet(0.01).holes({"radius": 0.0401785}, 0.05, (1.49973 / 2) - 0.05, 0)
result = result.faces("+Z").fillet(0.01).holes({"radius": 0.0401785}, 0.05, -(1.49973 / 2) + 0.05, 0)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")