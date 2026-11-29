from cadquery import cq

# Step 1: Create a rectangular base sketch with dimensions 1.5 units in length and 1.02857 units in width.
rectangular_base = cq.Workplane("XY").rect(1.5, 1.02857)

# Step 2: Extrude the base sketch to the specified height of 0.17143 units to create the rectangular prism.
rectangular_prism = rectangular_base.extrude(0.17143)

# Step 3 & 4: Create four circular sketches on the top face of the prism, each representing a hole and positioned near a corner with specified offsets from the edges, then cut these holes through the prism.
holes = (
    rectangular_prism
    .faces("+Z")  # Select the top face
    .hole(0.095635 / 2, 0.17143)  # Create a hole with the specified diameter
    .translate((0.263507, 0.219429, 0))  # Position the first hole
    .hole(0.095635 / 2, 0.17143)  # Create a hole with the specified diameter
    .translate((1.5 - 2 * 0.263507, 0, 0))  # Position the second hole
    .hole(0.095635 / 2, 0.17143)  # Create a hole with the specified diameter
    .translate((0, 1.02857 - 2 * 0.219429, 0))  # Position the third hole
    .hole(0.095635 / 2, 0.17143)  # Create a hole with the specified diameter
    .translate((-1.5 + 2 * 0.263507, 0, 0))  # Position the fourth hole
)

# Save the output with .val().exportStl("MCTS.stl")
holes.val().exportStl("MCTS.stl")