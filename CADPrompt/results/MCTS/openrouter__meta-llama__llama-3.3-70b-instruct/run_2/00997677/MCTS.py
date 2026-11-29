from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 0.75 units in width to form the base of the inverted table.
base_sketch = cq.Sketch()
base_sketch.rect(1.5, 0.75)

# Step 2: Extrude the base sketch by 0.034954 units to form the base of the inverted table.
base = cq.Workplane('XY').add(base_sketch).extrude(0.034954)

# Step 3: Create two smaller rectangles, each with dimensions 0.35911 units in length and 0.581568 units in width, and position them symmetrically at each end of the larger rectangle with a margin of 0.055864 units from the edge of the base rectangle.
small_rect_sketch = cq.Sketch()
small_rect_sketch.rect(0.35911, 0.581568)
small_rect1 = cq.Workplane('XY').add(small_rect_sketch).extrude(0.699153)
small_rect2 = small_rect1.mirror(cq.Vector(0,1,0)) # mirror across the Y-axis
assembly = base.union(small_rect1.translate((0.5 - 0.35911/2 - 0.055864, 0, 0))).union(small_rect2.translate((-(0.5 - 0.35911/2 - 0.055864), 0, 0)))

# Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle.
final_assembly = assembly.translate((0, 0, -0.034954))

# Save the output as an STL file
final_assembly.val().exportStl("MCTS.stl")