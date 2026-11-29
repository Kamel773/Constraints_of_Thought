import cadquery as cq
# Parameters
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness
# 1. Create hollow cylinder
cylinder = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(width)
)
# 2. Cut box-shaped section
box_size = outer_diameter
# The box needs to intersect the pipe: position at one side
box = (
    cq.Workplane('XY')
    .box(box_size, box_size, width, centered=(False, False, False))
    .translate((outer_diameter / 2, -outer_diameter / 2, 0))
)
result = cylinder.cut(box)
# 3. Export STL
result.val().exportStl("MCTS_with_Const.stl")