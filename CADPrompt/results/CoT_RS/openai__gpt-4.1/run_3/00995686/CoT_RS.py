import cadquery as cq

# Parameters
d_outer = 0.702675  # Outer diameter
wall_thickness = 0.049281
width = 0.75

d_inner = d_outer - 2 * wall_thickness
radius_outer = d_outer / 2
radius_inner = d_inner / 2

# Create hollow cylinder
pipe = (
    cq.Workplane("XY")
    .circle(radius_outer)
    .circle(radius_inner)
    .extrude(width)
)

# Box for cutting (sector removal)
box_size = d_outer  # Both height (Y) and depth (Z)
# Center the box at the edge of the cylinder for sector removal
cut_box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, centered=(False, True, False))
    .translate((radius_outer, 0, width/2))
)

# Cut out the box from the pipe
result = pipe.cut(cut_box)

# Export as STL
result.val().exportStl("CoT_RS.stl")