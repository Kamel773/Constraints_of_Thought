from cadquery import cq

# Step 1: Sketch the side profile of the pedestal
sketch1 = cq.Sketch().rect(0.75, 0.5)
sketch2 = cq.Sketch().rect(0.5, 0.5).translate((0, -0.5))  # This line will be modified
sketch3 = cq.Sketch().rect(0.25, 0.5).translate((0, -1.0))  # This line will be modified

# Modify the lines to correctly create and position the sketches
sketch1 = cq.Sketch().rect(0.75, 0.5)
sketch2 = cq.Sketch().rect(0.5, 0.5)
sketch3 = cq.Sketch().rect(0.25, 0.5)

# Combine the sketches and apply the translations
pedestal = sketch1.combine(sketch2.val().translate((0, -0.5))).combine(sketch3.val().translate((0, -1.0)))

# Step 2: Extrude the sketched side profile of the pedestal
pedestal = pedestal.extrude(0.25)

# Step 3: Translate the 3D model of the pedestal to the final position
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Save the output as an STL file
pedestal.val().exportStl("MCTS.stl")