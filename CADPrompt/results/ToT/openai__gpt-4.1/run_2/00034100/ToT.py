import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) parameters
dia = 0.196206
hole_radius = dia / 2
hole_offset_from_top = 0.146132
hole_extrude_depth = height - hole_offset_from_top

# Slit parameters
slit_width = 0.007895
slit_depth = 0.196132
slit_length = (width / 2) + (dia / 2)  # extends from hole center to short edge

# Create base block
block = cq.Workplane("XY").box(length, width, height)

# Locate the top center
center_x = 0
center_y = 0

# Position for circular hole: center of top face, offset below top surface
hole_z = (height / 2) - hole_offset_from_top

# Cut the hole
block = (
    block
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, 0, -hole_offset_from_top))
    .hole(dia, hole_extrude_depth)
)

# Slit parameters:
# The slit runs from the top of the hole to the nearest short edge (width direction)
# We'll align the slit along the Y axis, starting from the hole center to width/2
slit_start_y = 0  # at hole center
slit_end_y = (width / 2)

# The slit will be a thin rectangle, extending from hole center to the edge
# The slit should go full height from top surface down to depth slit_depth

# Extrude a thin rectangle to make the slit
slit = (
    cq.Workplane("XY")
    .center(0, (slit_end_y + slit_start_y) / 2)
    .rect(slit_width, slit_end_y - slit_start_y)
    .extrude(-slit_depth)
)

# Move the slit up so its top aligns with the block's top surface
slit = slit.translate((0, 0, height / 2))

# Subtract the slit from the block
result = block.cut(slit)

# Export
result.val().exportStl("ToT.stl")