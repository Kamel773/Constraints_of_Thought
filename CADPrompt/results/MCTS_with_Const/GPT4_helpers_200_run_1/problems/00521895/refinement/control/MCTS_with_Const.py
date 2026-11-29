import cadquery as cq
# Create rectangular prism
result = cq.Workplane('XY').box(1, 0.75, 0.75)
# Create hollow cylinder (tube) parameters
cyl_height = 0.75
cyl_outer_radius = 0.25
cyl_inner_radius = 0.0
# Create hollow cylinder (outer minus inner)
tube = (
    cq.Workplane('XY')
    .center(0, 0)
    .circle(cyl_outer_radius)
    .circle(cyl_outer_radius - 0.05)
    .extrude(cyl_height)
)
# Position tube in center of prism
# The box is centered at (0,0,0), so extruding from z=0 matches
result = result.union(tube)
result.val().exportStl('MCTS_with_Const.stl')