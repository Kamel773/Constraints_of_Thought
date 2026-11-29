import cadquery as cq
# Create a new workplane
result = cq.Workplane('XY').rect(1.11043, 0.55953).extrude(1.0011)
result2 = cq.Workplane('XY').rect(1.27908, 0.619642).extrude(0.201835)
# Union the two results and export to STL
result = result.union(result2.translate((0.5, 0, 0)))
result.val().exportStl('CoV.stl')