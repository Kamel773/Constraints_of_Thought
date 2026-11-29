from cadquery import cq

# Step 1: Sketch the side profile of the pedestal
pedestal = (cq.Sketch()
           .rect(0.75, 0.5)
           .add(cq.Sketch()
                .rect(0.5, 0.5)
                .translate((0, -0.5))
                .val())
           .add(cq.Sketch()
                .rect(0.25, 0.5)
                .translate((0, -1.0))
                .val())
           .val())

# Step 2: Extrude the sketched side profile
pedestal = pedestal.extrude(0.25)

# Step 3: Translate the 3D model of the pedestal to the final position
pedestal = pedestal.translate((0.375, -0.25, 0))

# Save the output as an STL file
pedestal.val().exportStl("MCTS.stl")