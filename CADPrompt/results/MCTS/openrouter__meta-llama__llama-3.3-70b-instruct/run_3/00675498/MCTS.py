from cadquery import cq

# Step 1: Sketch a rectangle with dimensions approximately 0.75 units by 0.664347 units.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.75, 0.664347)

# Step 2: Sketch a right trapezoid with a height of 0.374227 units and bases of 0.280836 units and 0.562673 units,
# and attach the longer base to one end of the previously sketched rectangle.
trap_sketch = cq.Sketch()
trap_sketch.trapezoid(0.280836, 0.562673, 0.374227)

# Translate the trapezoid sketch before combining it with the rectangle sketch
trap_sketch = trap_sketch.translate((0.75 - 0.562673, 0))

# Combine the sketches
combined_sketch = rect_sketch.union(trap_sketch)

# Step 3: Extrude the combined sketch of the rectangle and trapezoid to a depth of 0.664347 units to form the tiered, rectangular object.
result = combined_sketch.extrude(0.664347)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")