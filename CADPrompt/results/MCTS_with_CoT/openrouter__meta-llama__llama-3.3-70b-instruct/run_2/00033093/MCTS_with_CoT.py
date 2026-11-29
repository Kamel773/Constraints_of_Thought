import cadquery as cq
# Step 1: Create a rectangular base sketch with dimensions 1.16102 units in length and 0.0729 units in width.
base_sketch = cq.Workplane("XY").rect(1.16102, 0.0729)

# Step 2: Extrude the base sketch to a height of 1.5 units to create the rectangular plate.
rectangular_plate = base_sketch.extrude(1.5)

# Step 3: Create two small symmetric holes with a diameter of 0.072899 units at the specified positions from the edges and top of the rectangle.
hole1 = cq.Workplane("XY").circle(0.072899 / 2).extrude(1.5)
hole1 = hole1.translate((0.252909 - 1.16102 / 2, 0, 1.5 - 0.595655))
hole2 = cq.Workplane("XY").circle(0.072899 / 2).extrude(1.5)
hole2 = hole2.translate((1.16102 / 2 - 0.127776, 0, 1.5 - 0.595655))

# Step 4: Perform a boolean subtraction operation to remove the material where the holes intersect the rectangular plate.
result = rectangular_plate.cut(hole1).cut(hole2)
result.val().exportStl("MCTS_with_CoT.stl")