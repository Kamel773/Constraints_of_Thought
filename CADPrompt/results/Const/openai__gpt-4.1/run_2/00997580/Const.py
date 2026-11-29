import cadquery as cq

# Step 1: Define dimensions for the main rectangular base
length = 1.125
width = 1.5
height = 0.06

# Step 4: Define slot dimensions
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03

# Step 2 & 3: Create the base solid by sketching and extruding
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 5: Sketch the slot rectangle on the top face, centered
slot_sketch = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
)

# Step 6: Cut-extrude the slot downwards into the base
result = slot_sketch.cutBlind(-slot_depth)

# Export as STL
result.val().exportStl("Const.stl")