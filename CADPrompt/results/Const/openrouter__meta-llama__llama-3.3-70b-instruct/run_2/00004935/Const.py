from cadquery import cq

diameter_base = 1.5
height_base = 0.114796
radius_base = diameter_base / 2
base_cylinder = cq.Workplane("XY").circle(radius_base).extrude(height_base)

diameter_top = 1.17857
height_top = 0.306123
radius_top = diameter_top / 2
top_cylinder = cq.Workplane("XY").circle(radius_top).extrude(height_top)

top_cylinder = top_cylinder.translate((0, 0, height_base))
result = base_cylinder.union(top_cylinder)
result.val().exportStl("Const.stl")