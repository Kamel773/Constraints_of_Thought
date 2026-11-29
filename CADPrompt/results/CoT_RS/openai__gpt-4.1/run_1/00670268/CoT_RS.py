import cadquery as cq

# Dimensions
d1 = 0.470339  # Diameter of main cylinder
h1 = 0.75      # Height of main cylinder

d2 = 0.152542  # Diameter of second cylinder (1/4 of d1)
h2 = 0.082627  # Height of second cylinder (1/8 of h1)

# Positioning
padding = 0.247881  # From edge of main cylinder to center of second cylinder
# The center offset from the main axis is:
# offset = (d1/2) - padding
center_offset = (d1 / 2) - padding

# Third cylinder
d3 = 0.075981  # Diameter (half of d2)
h3 = 0.190678  # Height (twice h2)

# Start modeling
result = (
    cq.Workplane("XY")
    # Main cylinder
    .circle(d1 / 2).extrude(h1)
    # Move to base for second cylinder
    .faces("<Z").workplane()
    .transformed(offset=(center_offset, 0, 0))
    # Second cylinder
    .circle(d2 / 2).extrude(h2)
    # Move to top of second cylinder for third cylinder
    .workplane(offset=h2)
    .circle(d3 / 2).extrude(h3)
)

# Rotate the assembly by -90 deg around Y-axis
result = result.rotate((0,0,0), (0,1,0), -90)

# Export as STL
result.val().exportStl("CoT_RS.stl")
