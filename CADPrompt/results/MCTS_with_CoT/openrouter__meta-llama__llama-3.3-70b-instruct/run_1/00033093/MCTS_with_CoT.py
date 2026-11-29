import cadquery as cq
# Create a base sketch for the rectangular plate
base_sketch = cq.Workplane("XY").rect(1.16102, 0.0729)
# Extrude the base sketch to a height of 1.5 units to create the rectangular plate
rectangular_plate = base_sketch.extrude(1.5)
# Create two circular sketches for the holes with a diameter of 0.072899 units at the specified positions
hole1 = cq.Workplane("XY").circle(0.072899 / 2).center(0.252909 - 1.16102 / 2, 0.0729 / 2).extrude(-1.5)
hole2 = cq.Workplane("XY").circle(0.072899 / 2).center(1.16102 / 2 - 0.127776, 0.0729 / 2).extrude(-1.5)
# Cut out the holes from the rectangular plate
result = rectangular_plate.cut(hole1).cut(hole2)
# Verify the position and symmetry of the cut-out holes to ensure accuracy and precision
top_face = result.faces("<Z").val()
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")