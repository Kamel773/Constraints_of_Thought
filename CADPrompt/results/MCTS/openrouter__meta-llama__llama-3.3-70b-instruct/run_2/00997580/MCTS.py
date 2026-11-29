from cadquery import cq

# Step 1: Sketch the larger rectangle on the XY plane
result = (cq.Workplane("XY")
             .rect(1.125, 1.5)  # Dimensions of the larger rectangle
             .extrude(0.06)  # Extrude to form the 3D rectangular base object
             .faces(">Z")  # Select the top face of the base object
             .workplane()  # Create a workplane on the top face
             .rect(0.3825, 0.7575).cutThruAll()  # Sketch and cut the smaller rectangle
             )

# Save the result to an STL file
result.val().exportStl("MCTS.stl")