from cadquery import cq

# Step 1: Sketch a rectangle with dimensions approximately 0.75units by 0.664347 units.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.75, 0.664347)

# Step 2: Sketch a right trapezoid with a height of 0.374227 units and bases of 0.280836 units and 0.562673 units,
# and attach the longer base to one end of the previously sketched rectangle.
trap_sketch = cq.Sketch()
trap_sketch.trapezoid(0.280836, 0.562673, 0.374227)
combined_sketch = rect_sketch.combine(trap_sketch.translate((0, -0.664347/2 + 0.374227/2)))

# Step 3: Extrude the combined sketch of the rectangle and trapezoid to a depth of 0.664347 units to form the tiered, rectangular object.
result = combined_sketch.extrude(0.664347)
result.val().exportStl("MCTS.stl")