from cadquery import cq

# Step 1: Create a sketch for the larger rectangular base object.
base_sketch = cq.Sketch()
base_sketch.rect(1.125, 1.5)

# Step 2: Extrude the sketch to form the base object with specified height.
base_object = cq.Workplane("XY").placeSketch(base_sketch).extrude(0.06)

# Step 3: Create a sketch for the smaller rectangular slot on the top face.
slot_sketch = cq.Sketch()
slot_sketch.rect(0.3825, 0.7575)
slot_sketch = slot_sketch.translate((1.125/2 - 0.3825/2, 1.5/2 - 0.7575/2))

# Step 4: Negatively extrude the slot sketch to form the slot with specified depth.
slot = cq.Workplane("XY").placeSketch(slot_sketch).extrude(-0.03)

# Combine the base object and the slot
result = base_object.cut(slot)

# Export the result as an STL file
result.val().exportStl("Const.stl")