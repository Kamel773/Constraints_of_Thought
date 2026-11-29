from cadquery import cq

# Step 1: Sketch an isosceles trapezium
trapezium = (cq.Sketch()
             .segment((0.3140515, 0), (0.3140515 + 0.628103, 0))  # bottom edge
             .segment((0.3140515 + 0.628103, 0), (0.009237 + 0.1200785, 0.722001))  # right edge
             .segment((0.009237 + 0.1200785, 0.722001), (-0.009237 + 0.1200785, 0.722001))  # top edge
             .segment((-0.009237 + 0.1200785, 0.722001), (0, 0))  # left edge
             .close()  # Close the sketch)

# Ensure the sketch is not empty before finalizing
if len(trapezium.vertices()) > 0:
    trapezium = trapezium.finalize()
else:
    print("Error: Sketch is empty.")

# Step 2: Extrude the sketched trapezium to form the 3D plate
if trapezium is not None:
    plate = trapezium.extrude(0.011084)
else:
    print("Error: Trapezium is None.")
    plate = None

# Step 3: Translate the extruded trapezoid plate to center it properly
if plate is not None:
    final_plate = plate.translate((-0.018474, 0, 0))
else:
    print("Error: Plate is None.")
    final_plate = None

# Export the final plate as an STL file
if final_plate is not None:
    final_plate.val().exportStl("MCTS.stl")
else:
    print("Error: Final plate is None.")