import cadquery as cq

# Parameters
ot_diameter = 0.702675  # outer diameter
wall = 0.049281          # wall thickness
width = 0.75             # length of the pipe

# Derived parameters
in_diameter = ot_diameter - 2 * wall
radius = ot_diameter / 2.0
height = width

# Create hollow cylinder
pipe = (
    cq.Workplane("XY")
    .circle(radius)
    .circle(radius - wall)
    .extrude(height)
)

# Box to cut out a sector
# Box covers a quarter sector (adjust as needed for different removal)
box_side = ot_diameter
box = (
    cq.Workplane("XY")
    .box(box_side, box_side, height, combine=False)
    .translate((box_side/2, 0, height/2))  # Move box to intersect sector
)

# Subtract the box from the pipe
pipe_sector = pipe.cut(box)

# Export
pipe_sector.val().exportStl("ToT.stl")