import cadquery as cq

# Parameters
outer_dia = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_dia = outer_dia - 2 * wall_thickness

# 1. Create hollow cylinder
hollow_cyl = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(width)
)

# 2. Make box for cutout
# The box will be positioned to remove a sector from the cylinder
box_size = outer_dia
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, combine=False)
    .translate((outer_dia / 2, 0, width / 2))
)

# 3. Cut the box from the hollow cylinder
result = hollow_cyl.cut(box)

# 4. Export the final solid
result.val().exportStl("MCTS_with_Const.stl")
