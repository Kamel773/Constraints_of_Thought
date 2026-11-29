from cadquery import cq

# Step 1: Sketch a square with dimensions 1.3125 inches by 1.3125 inches on the X-Y plane.
result = cq.Workplane("XY").rect(1.3125, 1.3125)

# Step 2: Extrude the square sketch to a height of 0.0625 inches to create the base plate.
result = result.extrude(0.0625)

# Step 3: Create four tiny circular holes, each with a diameter of 0.05 inches, positioning each one near a corner of the square base plate.
result = (result
     .faces("<Z").fillet(0.01)
     .faces(">Z").fillet(0.01)
     .vertices("<X and <Y").hole(0.025, 0.1)
     .vertices(">X and <Y").hole(0.025, 0.1)
     .vertices("<X and >Y").hole(0.025, 0.1)
     .vertices(">X and >Y").hole(0.025, 0.1)
    )

# Step 4: Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of 0.6875 inches, positioning it to intersect the square base plate in the middle and extend through it, then translate the entire assembly slightly in the Z-axis by approximately 0.03125 inches.
cylinder = (cq.Workplane("XY")
              .circle(0.5).extrude(0.6875)
              .faces("<Z").fillet(0.01)
              .faces(">Z").fillet(0.01)
              - cq.Workplane("XY")
              .circle(0.46875).extrude(0.6875)
             )
result = result.union(cylinder)
result = result.translate((0, 0, 0.03125))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")