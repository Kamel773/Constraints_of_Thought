from cadquery import cq

# Step 1: Sketch an isosceles trapezium
trapezium_sketch = (cq.Sketch()
                    .segment((0.3140515, 0), (0.3232885, 0))  # Bottom edge
                    .segment((0.3232885, 0), (0.1200785 + 0.009237, 0.722001))  # Right edge
                    .segment((0.1200785 + 0.009237, 0.722001), (-0.1200785 + 0.009237, 0.722001))  # Top edge
                    .segment((-0.1200785 + 0.009237, 0.722001), (-0.3140515, 0))  # Left edge
                    .close())

# Step 2: Extrude the trapezium sketch
trapezium_plate = cq.Workplane('XY').add(trapezium_sketch).extrude(0.011084)

# Step 3: Translate the extruded trapezoid plate
final_plate = trapezium_plate.translate((-0.018474, 0, 0))

# Export the final plate as an STL file
final_plate.val().exportStl("MCTS.stl")