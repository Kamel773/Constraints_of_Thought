import cadquery as cq

# Dimensions
base_length = 0.75
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789
width = 0.658737

# Create side profile (XY plane)
profile = (
    cq.Workplane("XY")
    # Draw base rectangle
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    # Draw upper step rectangle on top left of base
    .lineTo(step_length, base_height)
    .lineTo(step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Extrude profile to full width
pedestal = profile.extrude(width)

# Select top front edge of upper step for fillet
# The front face is at X=0, the top of upper step at Z=base_height+step_height
# We'll select the edge at (X=0 to step_length, Y=0, Z=base_height+step_height)
pedestal = pedestal.edges(
    cq.selectors.NearestToPointSelector((step_length, 0, base_height + step_height))
).fillet(0.02)

# Export as STL
pedestal.val().exportStl("MCTS_with_CoT.stl")