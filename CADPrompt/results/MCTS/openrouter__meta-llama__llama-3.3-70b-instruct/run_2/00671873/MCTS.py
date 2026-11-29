from cadquery import cq

# Step 1 & 3: Sketch two connected rectangles for the side profile of the pedestal
pedestal = (cq.Sketch()
              .rect(0.75, 0.658737)
              .rect(0.347368, 0.658737, mode='a')
              )

# Step 2: Extrude the sketched side profile to create the 3D model of the two-step pedestal
pedestal = (cq.Workplane("XY")
              .placeSketch(pedestal)
              .extrude(0.658737)
              )

# Save the output as an STL file
pedestal.val().exportStl("MCTS.stl")