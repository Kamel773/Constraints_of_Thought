import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Cylinder (hole) dimensions
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_offset_from_top = 0.146132  # Distance from the top of the block to the top of the hole

# Slit dimensions
slit_width = 0.007895
slit_depth = 0.196132  # Depth from the top surface
gap = 0.001  # Small extra gap to ensure slit extends past the edge

# 1. Create the main block
result = cq.Workplane("XY").box(length, width, height)

# 2. Create and cut the hole through the block
hole_depth = height - hole_offset_from_top
hole_center_z = (height / 2) - hole_offset_from_top - (hole_depth / 2)
result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .transformed(offset=(0, 0, -hole_offset_from_top))
    .hole(hole_diameter, hole_depth)
)

# 3. Create and cut the slit from the top surface, starting at the edge of the hole to the short edge of the block
# The slit runs along the Y axis from the hole center to the +Y edge
slit_length = (width / 2) - hole_radius + gap

# Slit workplane: on top, centered at (0, hole_radius, 0), so the slit starts at the top edge of the hole
slit_profile = (
    cq.Workplane("XY")
    .center(0, hole_radius)
    .rect(slit_width, slit_length)
)

# Extrude the slit downward
result = (
    result.cut(
        slit_profile.extrude(-slit_depth)
    )
)

# Export
result.val().exportStl("ToT.stl")