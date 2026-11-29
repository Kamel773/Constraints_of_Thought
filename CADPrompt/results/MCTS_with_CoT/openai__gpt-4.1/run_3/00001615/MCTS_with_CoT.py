import cadquery as cq
cyl_diam = 0.6
cyl_height = 1.5
cut_length = 0.235
cut_width = cyl_diam
cut_height = 0.292
cylinder = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height)
cutout = (
    cq.Workplane('XY')
    .center(0, 0)
    .transformed(offset=(0, 0, cyl_height))
    .box(cut_length, cut_width, cut_height, centered=(True, True, False))
)
result = cylinder.cut(cutout)
result.val().exportStl("MCTS_with_CoT.stl")