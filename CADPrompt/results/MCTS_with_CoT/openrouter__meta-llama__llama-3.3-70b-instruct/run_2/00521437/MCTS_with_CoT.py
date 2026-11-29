import cadquery as cq
from cadquery import Vector
base_sketch = cq.Workplane("XY").rect(0.03547, 1.27689)
base_solid = base_sketch.extrude(0.14188)
hole_sketch = cq.Workplane("XY").rect(0.03547, 0.5677508).center(0, 0).translate(Vector(-0.628645, 0, 0))
hole_solid = hole_sketch.extrude(0.14188 + 0.094585)
result = base_solid.cut(hole_solid)
result.val().exportStl("MCTS_with_CoT.stl")