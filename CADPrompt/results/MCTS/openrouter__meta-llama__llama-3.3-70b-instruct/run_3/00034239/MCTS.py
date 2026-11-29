from cadquery import cq

# Create a base sketch of a rectangle with dimensions 1.5 units in length and 1.2 units in width.
rect_prism = cq.Workplane("XY").rect(1.5, 1.2)

# Extrude the base sketch to a height of 0.15 units to form the rectangular prism.
rect_prism = rect_prism.extrude(0.15)

# Create a new sketch on the top face of the prism and draw three circles representing the large central hole and two smaller holes.
top_face = rect_prism.faces(">Z").workplane()
circle_sketch = (top_face.circle(0.3375 / 2)
                   .move(-0.3375, 0)
                   .circle(0.0984 / 2)
                   .move(0.675, 0)
                   .circle(0.0984 / 2))

# Cut these holes through the prism.
result = rect_prism.cut(circle_sketch.cutThruAll())

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")