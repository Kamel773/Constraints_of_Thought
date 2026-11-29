from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 1.2 units in width to define the base of the rectangular prism.
rect_prism = cq.Workplane("XY").rect(1.5, 1.2)

# Step 2: Extrude the base sketch to a height of 0.15 units to create the rectangular prism.
rect_prism = rect_prism.extrude(0.15)

# Step 3: Create a sketch on the top face of the prism with a large circular hole in the center and two smaller circular holes on the left and right sides.
hole_sketch = (
    cq.Workplane("XY")
    .circle(0.3375).center(0, 0)  # large central hole
    .circle(0.0984).center(-0.6, 0)  # smaller hole on the left
    .circle(0.0984).center(0.6, 0)   # smaller hole on the right
)

# Step 4: Extrude the sketch to cut out the holes from the prism.
result = rect_prism.cut(hole_sketch.extrude(0.15))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")