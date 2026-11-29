from cadquery import cq

# Step 1 & 3: Sketch the side profile of the pedestal by drawing two connected rectangles
pedestal = (cq.Sketch()
             .rect(0.75, 0.658737)
             .rect(0.347368, 0.658737, mode="s")
              )

# Step 2: Extrude the sketched side profile to create the 3D model of the two-step pedestal
pedestal = (cq.Workplane("XY")
             .placeSketch(pedestal)
             .extrude(0.284211)
             .faces("<Z")
             .workplane(centerOption="CenterOfMass")
             .rect(0.347368, 0.658737)
             .extrude(0.135789)
              )

# Save the output with.val().exportStl("MCTS.stl")
pedestal.val().exportStl("MCTS.stl")