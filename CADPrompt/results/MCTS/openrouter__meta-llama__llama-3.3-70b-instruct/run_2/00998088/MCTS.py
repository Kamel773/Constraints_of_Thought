from cadquery import cq

# Step 1: Create a sketch of a long rectangle with dimensions 1.5 units in length and 0.413793 units in width.
rect_sketch = cq.Sketch()
rect_sketch = rect_sketch.rect(1.5, 0.413793)

# Step 2: Extrude the sketch of the long rectangle by 0.031034 units in height to create the base rectangular plate.
rect_plate = rect_sketch.val().extrude(0.031034)

# Step 3: Create two sketches of small rectangles with calculated dimensions and rounded edges at two corners corresponding to the longer edge of the rectangle.
small_rect_length = (1.5 - 1.28276) / 2
small_rect_width = 0.413793 - 0.31034
small_rect_sketch1 = cq.Sketch()
small_rect_sketch1 = small_rect_sketch1.rect(small_rect_length, small_rect_width)
small_rect_sketch1 = small_rect_sketch1.fillet(0.025, [(0, 0), (small_rect_length, 0)])
small_rect_sketch2 = small_rect_sketch1.translate((0, 0.413793 - small_rect_width))

# Step 4: Negatively extrude the small rectangle sketches to create symmetrically placed cutouts with rounded edges at two corners of the rectangular plate.
result = rect_plate.cut(small_rect_sketch1.val().extrude(-0.031034)).cut(small_rect_sketch2.val().extrude(-0.031034))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")