from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.5 units in length and 0.75 units in width to form the base of the tiered object.
base_sketch = cq.Sketch()
base_sketch.rect(0.5, 0.75)

# Step 2: Extrude the base sketch to a height of 0.15 units to create the lower section of the tiered object.
base = cq.Workplane("XY").placeSketch(base_sketch).extrude(0.15)

# Step 3: Sketch another rectangle on top of the first, positioned at one end, with dimensions 0.5 units in length and 0.35 units in width to form the upper section of the tiered object.
upper_sketch = cq.Sketch()
upper_sketch.rect(0.5, 0.35)
upper = cq.Workplane("XY").placeSketch(upper_sketch).extrude(0.15)

# Position the upper block on top of the lower block
upper = upper.translate((0, 0.2, 0.15))

# Combine the upper and lower blocks
tiered_object = base.union(upper)

# Step 4: Cut a circular hole with a diameter of 0.2 units through the center of the upper block, extending through both the upper and lower blocks.
cylinder = cq.Workplane("XY").circle(0.1).extrude(0.3)
cylinder = cylinder.translate((0, 0.2, -0.15))
tiered_object = tiered_object.cut(cylinder)

tiered_object = tiered_object.translate((0, -0.2, -0.075))

tiered_object.val().exportStl("MCTS.stl")