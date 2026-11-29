import cadquery as cq

# Parameters
d_outer = 0.702675  # Outer diameter
wall = 0.049281    # Wall thickness
width = 0.75       # Length of pipe

d_inner = d_outer - 2 * wall
radius_outer = d_outer / 2
radius_inner = d_inner / 2

# Create hollow cylinder (pipe)
pipe = (
    cq.Workplane("XY")
    .circle(radius_outer)
    .circle(radius_inner)
    .extrude(width)
)

# Parameters for cutting box
box_size = d_outer  # Box height and depth equal to cylinder's diameter
box_width = width

# The box will be positioned to cut a sector (about 1/4) of the pipe
# We'll move the box so that its edge aligns with the pipe's center
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, box_width, centered=(False, False, False))
    # Position the box so its X=0, Y=0, Z=0 corner is at the cylinder's center
    .translate((0, 0, 0))
)

# Subtract the box from the pipe
pipe_cut = pipe.cut(box)

# Export to STL
pipe_cut.val().exportStl("ToT.stl")