import cadquery as cq
# Create a rectangular base sketch with dimensions 1.16102 units in length and 0.0729 units in width.
base_sketch = cq.Workplane("XY").rect(1.16102, 0.0729)
# Extrude the base sketch to a height of 1.5 units to create the rectangular plate.
plate = base_sketch.extrude(1.5)
# Create two small symmetric holes with a diameter of 0.072899 units at the specified positions and depths in the rectangular plate.
hole1 = cq.Workplane("XY").circle(0.072899 / 2).extrude(-1.5)
hole1 = hole1.translate((0.252909 - 1.16102 / 2, 0, 1.5 - 0.595655))
hole2 = hole1.mirror(cq.Vector(1, 0, 0))
hole2 = hole2.translate((1.16102, 0, 0))
# Perform a boolean subtraction operation to remove the material from the rectangular plate where the holes intersect with it.
result = plate.cut(hole1).cut(hole2)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")