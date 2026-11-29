from cadquery import cq

# Step 1: Sketch an isosceles trapezium with a base angle of approximately 70 degrees,
# having a bottom length of 0.628103 units and a top length of 0.240157 units, and a height of 0.722001 units.
trapezium_sketch = cq.Sketch()
trapezium_sketch.segment((0, 0), (0.628103 / 2, 0))
trapezium_sketch.segment((0.628103 / 2, 0), (0.240157 / 2 + 0.009237, 0.722001))
trapezium_sketch.segment((0.240157 / 2 + 0.009237, 0.722001), (-0.240157 / 2 + 0.009237, 0.722001))
trapezium_sketch.segment((-0.240157 / 2 + 0.009237, 0.722001), (-0.628103 / 2, 0))
trapezium_sketch.close()

# Step 2: Position the top edge of the trapezium to be horizontally centered and shifted slightly to the right by 0.009237 units from the center of the bottom edge.
# This step is already considered in the sketch.

# Step 3: Extrude the trapezium sketch by 0.011084 units to form the 3D plate.
trapezium_plate = trapezium_sketch.val().extrude(0.011084)

# However, we need to ensure that we're calling extrude on the Face object, not Edge. We can achieve this by using the faces method provided by cadquery.
trapezium_plate = trapezium_sketch.faces().extrude(0.011084)

# Step 4: Translate the extruded trapezoid plate slightly to the left by 0.018474 units to center it properly.
trapezium_plate = trapezium_plate.translate((-0.018474, 0, 0))

# Save the output with.val().exportStl("MCTS.stl")
trapezium_plate.val().exportStl("MCTS.stl")