import cadquery as cq

# Parameters
d_outer = 0.702675  # Outer diameter
wall_thickness = 0.049281
height = 0.75

d_inner = d_outer - 2 * wall_thickness
radius_outer = d_outer / 2
radius_inner = d_inner / 2

# Create hollow cylinder
hollow_cylinder = (
    cq.Workplane('XY')
    .circle(radius_outer)
    .circle(radius_inner)
    .extrude(height)
)

# Box for cutting out the sector
box_size = d_outer  # Length and width of the box
box = (
    cq.Workplane('XY')
    .box(box_size, box_size, height, centered=(True, False, False))
    .translate((0, radius_outer, 0)) # Move box so it intersects the cylinder sector
)

# Subtract box from hollow cylinder
pipe_with_sector_removed = hollow_cylinder.cut(box)

# Export the result
pipe_with_sector_removed.val().exportStl("CoT.stl")