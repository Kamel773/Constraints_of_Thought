from cadquery import cq

# Step 1: Sketch the first right trapezoid
first_trapezoid = (cq.Sketch()
                   .segment((0, 0), (1.11043, 0))
                   .segment((1.11043, 0), (1.11043, 0.625913))
                   .segment((1.11043, 0.625913), (0, 0.625913))
                   .segment((0, 0.625913), (0, 0))
                   .close())

# Step 2: Extrude the first trapezoid sketch to a width of 1.0011 units
first_prism = first_trapezoid.extrude(1.0011)

# Step 3: Sketch and extrude the second right trapezoid
second_trapezoid = (cq.Sketch()
                    .segment((0, 0), (1.27908, 0))
                    .segment((1.27908, 0), (1.27908, 0.75))
                    .segment((1.27908, 0.75), (0, 0.75))
                    .segment((0, 0.75), (0, 0))
                    .close())
second_prism = second_trapezoid.extrude(0.201835)

# Step 4: Translate and rotate the second trapezoidal prism to align properly with one side of the first trapezoidal prism
second_prism_translated = second_prism.translate((0, 0.625913 / 2 + 0.75 / 2, 1.0011 / 2 - 0.201835 / 2))
combined_prisms = first_prism.union(second_prism_translated)

# Save the output as an STL file
combined_prisms.val().exportStl("MCTS.stl")