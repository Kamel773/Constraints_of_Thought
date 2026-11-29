from cadquery import cq

# Create a sketch in the ZX plane of a right triangle with a base of 0.75 units and a height of 0.75 units.
triangle = cq.Workplane("ZX").moveTo(0, 0).lineTo(0.75, 0).lineTo(0, 0.75).close()

# Extrude the triangular sketch to a thickness of0.03 units to form the right triangular prism.
prism = triangle.extrude(0.03)

# Translate the extruded triangular prism along the Y-axis to center it.
# First, we need to calculate the distance to translate, which is half of the base length in this case
translate_distance = -0.75 / 2
centered_prism = prism.translate((0, translate_distance, 0))

# The final step of aligning the center of the prism with the Y-axis origin is implicitly handled by the translation above
# Now, export the final result as an STL file
result = centered_prism.val()
result.exportStl("MCTS.stl")