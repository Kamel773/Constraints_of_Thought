import cadquery as cq
from cadquery import Vector
# Define the points for the irregular rhombus
points = [Vector(-0.215997, -0.071707), Vector(0.283196/2 - 0.086266, -0.571139/2 + 0.128415), Vector(0.283196/2 + 0.154673, 0.571139/2 - 0.103869), Vector(0.283196/3 - 0.094331, 0.571139 - 0.45031)]
# Create a sketch of the irregular rhombus
sketch = cq.Workplane('XY').polyline(points).close()
# Extrude the sketch to form the main body of the excavator
body = sketch.extrude(0.493701)
# Create a rectangular prism
prism = cq.Workplane('XY').rect(0.1323, 0.78659).extrude(0.203642)
# Rotate and translate the prism
prism = prism.rotateAboutCenter(Vector(0,0,1), -41.7).translate(Vector(0.223543, -0.361526, 0.301748))
# Attach the prism to the center of one of the extruded edges on the rhombus
result = body.union(prism)
# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")