import cadquery as cq
import math
radius = 1.5 / 2
height = 0.440903
cyl = cq.Workplane('XY').circle(radius).extrude(height, both=False)
bbox = cyl.val().BoundingBox()
length_x = bbox.xmax - bbox.xmin
length_y = bbox.ymax - bbox.ymin
length_z = bbox.zmax - bbox.zmin
assert math.isclose(length_x, 1.5, rel_tol=1e-6), f"Diameter along X ({length_x}) does not match 1.5"
assert math.isclose(length_y, 1.5, rel_tol=1e-6), f"Diameter along Y ({length_y}) does not match 1.5"
assert math.isclose(length_z, height, rel_tol=1e-6), f"Height along Z ({length_z}) does not match {height}"
cyl.val().exportStl("MCTS_with_CoT.stl")