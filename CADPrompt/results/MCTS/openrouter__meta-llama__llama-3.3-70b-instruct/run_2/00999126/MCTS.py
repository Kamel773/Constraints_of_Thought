from cadquery import cq

# Step 1: Sketch a base rectangle with a length of 1.48234 units and a width of 0.413495 units.
result = cq.Workplane("XY").rect(1.48234, 0.413495).extrude(0.039009)

# Step 2: Add the two rectangular cutouts to the base sketch, one on the left edge and one on the right edge, with their respective dimensions and positions.
result = result.faces('>Z').rect(0.147465, 0.183609).translate((1.48234 - 0.147465 - 0.115044, 0)).cutBlind(0.039009)
result = result.faces('>Z').rect(0.320737, 0.187173).translate((-0.101171, 0)).cutBlind(0.039009)

# Step 3: Adjust its position by translating it 0.008832 units in the X-axis and half the height upwards to center it vertically.
result = result.translate((0.008832, 0, -0.039009 / 2))

# Step 4: Verify the final 3D object's dimensions and positioning to ensure it matches the specified requirements.
result.val().exportStl("MCTS.stl")