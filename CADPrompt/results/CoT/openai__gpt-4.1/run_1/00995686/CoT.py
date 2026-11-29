import cadquery as cq

# Dimensions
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

# Create box for sector removal
box_size = d_outer  # Both height and depth
cut_box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, centered=(False, True, False))
    .translate((0, 0, 0))
)

# Move box so that it overlaps part of pipe (e.g., remove a quarter segment)
# Place box so one side is aligned with pipe axis, and it cuts a sector
cut_box = cut_box.translate((radius_outer, 0, width/2))

# Subtract the box from the pipe
pipe_cut = pipe.cut(cut_box)

# Export as STL
pipe_cut.val().exportStl("CoT.stl")
