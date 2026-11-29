from cadquery import cq

# Step 1: Sketch a square with dimensions 1.3125 inches by 1.3125 inches on the X-Y plane.
result = cq.Workplane("XY").rect(1.3125, 1.3125)

# Step 2: Extrude the square sketch to a height of 0.0625 inches to create the base plate.
result = result.extrude(0.0625)

# Step 3: Create four tiny circular holes, each with a diameter of 0.05 inches, positioned near each corner of the square base plate.
result = (result
     .faces("<Z").workplane().hole(0.025, 0.05).hole(0.025, 0.05)
     .translate((0.65625, 0, 0)).hole(0.025, 0.05).hole(0.025, 0.05)
     .translate((0, 0.65625, 0)).hole(0.025, 0.05).hole(0.025, 0.05)
)

# Create a hollow cylinder with an outer diameter of 1 inch and an inner diameter of 0.9375 inches, and extrude it to a height of 0.6875 inches.
result = (result
     .faces("<Z").workplane().hole(0.46875, 0.6875).hole(0.46875, 0.6875)
)

# Position this cylinder so that it intersects the square in the middle and extends through it.
result = result.union(cq.Workplane("XY").circle(0.5).extrude(0.6875).circle(0.46875).extrude(0.6875))

# The entire assembly should be translated slightly in the Z-axis by approximately 0.03125 inches.
result = result.translate((0, 0, 0.03125))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")