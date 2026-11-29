from cadquery import cq

# Step 1: Sketch the side profile of the pedestal
pedestal = (cq.Sketch()
            .rect(0.75, 0.5))

# To achieve the desired translation, we need to use the `translate` method on each sketch before adding it to the main sketch
sketch1 = cq.Sketch().rect(0.5, 0.5)
 sketch1 = sketch1.translate((0, -0.5))
 sketch2 = cq.Sketch().rect(0.25, 0.5)
 sketch2 = sketch2.translate((0, -1.0))

pedestal = (pedestal
            .add(sketch1)
            .add(sketch2))

# Step 2: Extrude the sketched side profile
pedestal = pedestal.extrude(0.25)

# Step 3: Translate the extruded 3D model
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Save the output as an STL file
pedestal.val().exportStl("MCTS.stl")