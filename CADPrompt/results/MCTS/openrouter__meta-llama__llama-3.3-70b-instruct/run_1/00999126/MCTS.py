from cadquery import cq

# Step 1: Sketch a base rectangle with a length of 1.48234 units and a width of 0.413495 units.
result = cq.Workplane("XY").rect(1.48234, 0.413495)

# Step 2: Add two rectangular cutouts to the base sketch, one on the left edge with dimensions 0.320737 units by 0.187173 units and one on the right edge with dimensions 0.147465 units by 0.183609 units, positioning them 0.101171 units and 0.115044 units from the respective edges,
result = result.cut(cq.Workplane("XY").rect(0.320737, 0.187173).translate((-0.5 * 1.48234 + 0.101171), 0))
result = result.cut(cq.Workplane("XY").rect(0.147465, 0.183609).translate((0.5 * 1.48234 - 0.147465 - 0.115044), 0))

# Step 3: Extrude the sketch to the specified height of 0.039009 units to create the final 3D object and then adjust its position by translating it 0.008832 units in the X-axis and half the height upwards to center it vertically.
result = result.extrude(0.039009).translate((0.008832, 0, 0.5 * 0.039009))

# Step 4: Verify the object's dimensions and position to ensure accuracy and completeness of the final 3D model.
result.val().exportStl("MCTS.stl")