import cadquery as cq
import math
# Step 1: Sketch the irregular rhombus
pts = [(-0.215997, -0.071707), (0.056332, -0.1271545), (0.295271, 0.1827005), (0.000398, 0.120829)]
sketch = (
    cq.Workplane("XY")
    .moveTo(*pts[0])
    .lineTo(*pts[1])
    .lineTo(*pts[2])
    .lineTo(*pts[3])
    .close()
)
# Step 2: Extrude the rhombus to create the main body
main_body = sketch.extrude(0.493701)
# Step 3: Create the rectangular prism
prism = (
    cq.Workplane("XY")
    .box(0.1323, 0.78659, 0.203642, centered=(True, True, True))
)
# Step 4: Rotate the prism by -41.7 degrees about Z
prism = prism.rotate((0, 0, 0), (0, 0, 1), -41.7)
# Step 5: Translate the prism to the specified position
prism = prism.translate((0.223543, -0.361526, 0.301748))
# Step 6: Combine the two solids
result = main_body.union(prism)
result.val().exportStl("MCTS_with_Const.stl")