from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 0.75 units in width to form the base of the inverted table.
base_sketch = cq.Sketch()
base_sketch.rect(1.5, 0.75)

# Step 2: Extrude the base sketch by 0.034954 units to form the base of the inverted table.
base = cq.Workplane("XY").placeSketch(base_sketch).extrude(0.034954)

# Step 3: Create two smaller rectangles, each with dimensions 0.35911 units in length and 0.581568 units in width, and place them symmetrically at each end of the larger rectangle with a margin of 0.055864 units from the edge of the base rectangle.
small_rect_sketch = cq.Sketch()
small_rect_sketch.rect(0.35911, 0.581568)
small_rect1 = (cq.Workplane("XY")
                .placeSketch(small_rect_sketch)
                .extrude(0.699153)
                .translate((0.5 - 0.055864 - 0.35911/2, 0, 0)))
small_rect2 = (cq.Workplane("XY")
                .placeSketch(small_rect_sketch)
                .extrude(0.699153)
                .translate((-0.5 + 0.055864 + 0.35911/2, 0, 0)))

# Combine the base and the two smaller rectangles
inverted_table = base.union(small_rect1).union(small_rect2)

# Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle
inverted_table = inverted_table.translate((0, 0, -0.034954))

# Save the output as an STL file
inverted_table.val().exportStl("MCTS.stl")