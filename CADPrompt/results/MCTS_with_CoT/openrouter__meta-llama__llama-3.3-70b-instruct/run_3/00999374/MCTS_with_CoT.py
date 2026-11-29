import cadquery as cq; import numpy as np
# Create a sketch of an irregular rhombus
pts = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]
pts.append(pts[0]) # Close the loop
rhombus = cq.Workplane('XY').polyline(pts).close().extrude(0.493701)
# Create a rectangular prism
prism = cq.Workplane('XY').box(0.1323, 0.78659, 0.203642).rotateAboutCenter((0,0,1), -41.7).translate((0.223543, -0.361526, 0.301748))
# Attach the prism to the center of one of the extruded edges on the rhombus
result = rhombus.union(prism)
result.val().exportStl("MCTS_with_CoT.stl")