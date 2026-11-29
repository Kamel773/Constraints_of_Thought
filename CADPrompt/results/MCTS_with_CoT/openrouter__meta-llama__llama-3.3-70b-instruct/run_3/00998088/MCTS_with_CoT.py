import cadquery as cq
# Create a sketch of a long rectangle with dimensions 1.5 units in length and 0.413793units in width.
base_sketch = cq.Workplane("XY").rect(1.5, 0.413793)
# Extrude the base sketch to a height of 0.031034units.
base_solid = base_sketch.extrude(0.031034)
# Calculate dimensions for small rectangles
small_length = (1.5 - 1.28276) / 2
small_width = 0.413793 - 0.31034
# Create two sketches of small rectangles with calculated dimensions and rounded edges at two corners corresponding to the longer edge of the rectangle.
sketch1 = cq.Workplane("XY").rect(small_length, small_width).edges("<>|\").fillet(0.025)
sketch2 = cq.Workplane("XY").rect(small_length, small_width).edges("<>|\").fillet(0.025)
# Negatively extrude the small rectangle sketches to create cutouts with rounded edges at two corners of the rectangular plate.
cutout1= sketch1.extrude(-031034)
cutout2= sketch2.extrude(-0.031034)
# Combine the base solid and cutouts to create the final solid.
result = base_solid.cut(cutout1.val()).cut(cutout2.val())
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")