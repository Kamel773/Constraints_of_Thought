import cadquery as cq

# Parameters
groove_outer_dia = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_dia = groove_outer_dia - 2 * wall_thickness
radius_outer = groove_outer_dia / 2
radius_inner = inner_dia / 2

# 1. Create hollow cylinder (pipe)
hollow_cyl = (
    cq.Workplane("XY")
    .circle(radius_outer)
    .circle(radius_inner)
    .extrude(width)
)

# 2. Create sector-removing box
# The box is sized to be at least as big as the cylinder cross-section
# It is placed so that it removes about 1/4 of the pipe (a sector)
# Adjust position to cut from the side, not the center
box_size = groove_outer_dia
cut_box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, combine=False)
    .translate((radius_outer/2 + box_size/4, 0, width/2))
)

# 3. Subtract the box from the hollow cylinder
result = hollow_cyl.cut(cut_box)

# 4. Export the final solid
result.val().exportStl("MCTS_with_Const.stl")
