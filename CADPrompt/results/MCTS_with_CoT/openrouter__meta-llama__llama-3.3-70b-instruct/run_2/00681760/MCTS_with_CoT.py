import cadquery as cq
# Define the rectangle
rect = cq.Workplane("XY").rect(0.525, 0.75).extrude(0.1125)
# Define the trapezium sketch
trap_sketch = cq.Workplane("XY").moveTo(0, 0.75/2).lineTo(0.525, 0.75/2).lineTo(0.525, 0.75/2 + 0.1125).lineTo(0.3, 0.75/2 + 0.1125).close()
# Attach the trapezium to the rectangle and extrude
result = rect.union(trap_sketch.extrude(-0.75, combine=True))
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")