import cadquery as cq
# Create rectangular prism
result = cq.Workplane('XY').box(1, 0.75, 0.75)
# Tube parameters
cyl_height = 0.75
cyl_outer_radius = 0.25
cyl_inner_radius = cyl_outer_radius - 0.05
# Create outer cylinder (tube)
tube = (
    cq.Workplane('XY')
    .center(0, 0)
    .workplane(offset=0.75/2)
    .circle(cyl_outer_radius)
    .circle(cyl_inner_radius)
    .extrude(cyl_height, both=False)
)
# Union tube to box
result = result.union(tube)
result.val().exportStl('MCTS_with_Const.stl')