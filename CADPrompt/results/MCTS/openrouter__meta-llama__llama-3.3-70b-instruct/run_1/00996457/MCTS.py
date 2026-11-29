from cadquery import cq

# Create a new CadQuery script
result = cq.Workplane("XY").tag("base")

# Step 1: Create a sketch of two overlapping circles with radii of 0.489821 units
result = (result
    .circle(0.489821).tag("circle1")
    .moveTo(-0.260308/2, 0)
    .circle(0.489821).tag("circle2")
)

# Step 2: Add two smaller overlapping circles with radii of 0.319623 units to the existing sketch
result = (result
    .circle(0.319623).tag("hole1")
    .moveTo(-0.260308/2, 0)
    .circle(0.319623).tag("hole2")
)

# Step 3: Extrude the resulting 2D shape to a height of 0.006808 units
result = result.extrude(0.006808)

# Step 4: Verify the dimensions and positioning of the final 3D object
result = result.val().exportStl("MCTS.stl")