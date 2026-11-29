import cadquery as cq

# Parameters
d_outer = 0.702675  # Outer diameter
wall_thickness = 0.049281
width = 0.75

d_inner = d_outer - 2 * wall_thickness

# Create hollow cylinder
hollow_cyl = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(width)
)

# Box dimensions for cutting a sector
box_size = d_outer  # height and depth
box_width = width

# Position the box to cut a sector
# Place the box so it is tangent to the center and covers one side
box = (
    cq.Workplane('XY')
    .box(box_size, box_size, box_width, combine=False)
    .translate((d_outer / 2, 0, width / 2))
)

# Cut box from cylinder
result = hollow_cyl.cut(box)

# Export STL
result.val().exportStl('ToT.stl')