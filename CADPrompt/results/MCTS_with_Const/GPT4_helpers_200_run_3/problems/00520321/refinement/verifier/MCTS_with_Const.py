import cadquery as cq
length = 1.23418
width = 0.617188
height = 0.75
cyl_diameter = 0.380469
cyl_height = 0.140625
padding = 0.118359
result = cq.Workplane('XY').box(length, width, height)
x1 = -0.5 * length + padding + 0.5 * cyl_diameter
x2 = 0.5 * length - padding - 0.5 * cyl_diameter
y = 0
z = -0.5 * height - 0.5 * cyl_height
cyl1 = cq.Workplane('XY').center(x1, y).workplane(offset=z).circle(0.5 * cyl_diameter).extrude(cyl_height)
cyl2 = cq.Workplane('XY').center(x2, y).workplane(offset=z).circle(0.5 * cyl_diameter).extrude(cyl_height)
result = result.union(cyl1).union(cyl2)
result.val().exportStl("MCTS_with_Const.stl")