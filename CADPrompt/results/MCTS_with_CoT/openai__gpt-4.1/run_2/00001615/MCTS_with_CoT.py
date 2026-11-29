import cadquery as cq

cyl_height = 1.5
cyl_diam = 0.6
cyl_radius = cyl_diam / 2
cut_length = 0.235
cut_width = cyl_diam
cut_height = 0.292

cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

cut_prism = (
    cq.Workplane("XY")
    .center(0, 0)
    .box(cut_length, cut_width, cut_height, combine=False)
    .translate((0, 0, cyl_height - cut_height / 2))
)

result = cylinder.cut(cut_prism)

result.val().exportStl("MCTS_with_CoT.stl")