from cadquery import cq

# Create a sketch of a rectangle with a length of 1.125 units and a width of 1.5 units.
rect_sketch = cq.Workplane("XY").rect(1.125, 1.5)

# Extrude the rectangular sketch to a height of 0.039474 units to create the base of the object.
rect_extrude = rect_sketch.extrude(0.039474)

# Create two circular holes on the left side of the rectangular object, positioned at the top and bottom, with each hole having a diameter of 0.059211 units.
cylinder1 = cq.Workplane("XY").circle(0.059211/2).extrude(0.039474)
cylinder2 = cq.Workplane("XY").circle(0.059211/2).extrude(0.039474)

# Position the two circular holes inset from the left edge by 0.108553 units in length and 0.098684 units in width, and aligned with the top and bottom edges of the rectangular object.
result = (rect_extrude
      - cylinder1.translate((0.108553, 0.751316, 0))
      - cylinder2.translate((0.108553, -0.751316, 0)))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")