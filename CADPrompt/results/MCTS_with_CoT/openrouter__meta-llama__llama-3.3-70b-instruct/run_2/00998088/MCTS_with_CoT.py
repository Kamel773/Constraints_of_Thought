import cadquery as cq
# Create a sketch of a long rectangle with dimensions 1.5 units in length and 0.413793 units in width.
base_sketch = cq.Workplane('XY').rect(1.5, 0.413793)
# Extrude the base sketch to the specified thickness of 0.031034 units in height.
base_solid = base_sketch.extrude(0.031034)
# Calculate dimensions for small rectangles
small_rect_length = (1.5 - 1.28276) / 2
small_rect_width = 0.413793 - 0.31034
# Create two sketches of small rectangles with calculated dimensions and rounded edges at two corners corresponding to the longer edge of the rectangle
small_sketch1 = cq.Workplane('XY').rect(small_rect_length, small_rect_width).fillet(0.025)
small_sketch2 = cq.Workplane('XY').rect(small_rect_length, small_rect_width).fillet(0.025)
# Negatively extrude the small rectangle sketches to create symmetrically placed cutouts with rounded edges at two corners of the rectangular plate.
result = base_solid - small_sketch1.extrude(-0.031034).translate((1.5 / 2 - small_rect_length / 2, 0.413793 / 2 - small_rect_width / 2, 0)).val() - small_sketch2.extrude(-0.031034).translate((1.5 / 2 - small_rect_length / 2, -0.413793 / 2 + small_rect_width / 2, 0)).val()
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")