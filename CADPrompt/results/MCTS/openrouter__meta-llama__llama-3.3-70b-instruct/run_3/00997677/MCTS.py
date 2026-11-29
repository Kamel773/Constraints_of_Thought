from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 0.75 units in width to form the base of the inverted table.
base_sketch = cq.Sketch()
base_sketch = base_sketch.rect(1.5, 0.75).finalize()
base = cq.Workplane('XY').placeSketch(base_sketch).extrude(0.034954)

# Step 2: Create two smaller rectangles, each with dimensions 0.35911 units in length and 0.581568 units in width, and position them symmetrically at each end of the larger rectangle with a margin of 0.055864 units from the edge of the base rectangle.
small_rect_sketch = cq.Sketch()
small_rect_sketch = small_rect_sketch.rect(0.35911, 0.581568).finalize()
small_rect1 = cq.Workplane('XY').placeSketch(small_rect_sketch).extrude(0.699153)
small_rect2 = cq.Workplane('XY').placeSketch(small_rect_sketch).extrude(0.699153)

# Position small rectangles
small_rect1 = small_rect1.translate((0.5 - 0.055864 - 0.35911/2, 0, 0))
small_rect2 = small_rect2.translate((-0.5 + 0.055864 + 0.35911/2, 0, 0))

# Combine all parts
result = base.union(small_rect1).union(small_rect2)

# Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle.
result = result.translate((0, 0, -0.034954))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")