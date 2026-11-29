import cadquery as cq

# Dimensions
leg_width = 0.416667
horizontal_height = 0.083333
horizontal_width = 2 * leg_width  # Distance between outer faces of legs
leg_height = 0.475 - horizontal_height
extrude_height = 0.475
hole_diameter = 0.1375

# Create U-shaped profile in the XY plane (tabletop at bottom)
# Step 1: Create outer rectangle and extrude
outer = (
    cq.Workplane("XY")
    .rect(horizontal_width, extrude_height)
    .extrude(1)
)

# Step 2: Cut inner rectangle to make the 'U' shape
inner_width = horizontal_width - 2 * leg_width
inner_height = extrude_height - horizontal_height
# Position inner rectangle so that the bottom aligns with outer and is inset horizontally
cutout = (
    cq.Workplane("XY")
    .rect(inner_width, inner_height)
    .extrude(1)
    .translate((0, horizontal_height / 2, 0))
)

# Subtract inner from outer to make the 'U'
result = outer.cut(cutout)

# Step 3: Reorient so horizontal section is on top as 'tabletop'
result = result.rotate((1, 0, 0), (0, 0, 0), 180)
# Step 4: Move so tabletop horizontal surface is at z=0
result = result.translate((0, 0, extrude_height))

# Add a hole at the center of the horizontal surface (tabletop)
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")
