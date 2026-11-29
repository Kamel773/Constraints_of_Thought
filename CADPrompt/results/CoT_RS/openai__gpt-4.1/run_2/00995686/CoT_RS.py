import cadquery as cq

# Parameters
d_outer = 0.702675  # outer diameter
wall_thickness = 0.049281
width = 0.75

d_inner = d_outer - 2 * wall_thickness
radius_outer = d_outer / 2
radius_inner = d_inner / 2

# Create hollow cylinder
hollow_cylinder = (
    cq.Workplane("XY")
    .circle(radius_outer)
    .circle(radius_inner)
    .extrude(width)
)

# The box for cutting
# Box dimensions: length = diameter (covers the whole cylinder),
# height = diameter (covers full height),
# width = same as cylinder width
box_length = d_outer
box_height = d_outer
box_width = width
# Place the box so it starts at the center and extends to one side
# This will remove approximately one quarter of the pipe
box_cut = (
    cq.Workplane("XY")
    .box(box_length, box_height, box_width, combine=False)
    .translate((d_outer/4, 0, width/2))
)

# Subtract the box from the hollow cylinder
pipe_with_section_removed = hollow_cylinder.cut(box_cut)

# Export STL
pipe_with_section_removed.val().exportStl("CoT_RS.stl")
