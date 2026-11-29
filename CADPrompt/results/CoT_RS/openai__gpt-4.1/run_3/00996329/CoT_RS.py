import cadquery as cq

# Dimensions
total_height = 0.083333  # Height of bracket
width = 0.333333         # Width (thickness of leg)
length = 0.666667        # Length of longer leg (0.75 - height)
leg_thickness = 0.083333 # Thickness of each L leg (same as height)

# Start a 2D sketch for the L profile
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(length, 0)
    .lineTo(length, leg_thickness)
    .lineTo(leg_thickness, leg_thickness)
    .lineTo(leg_thickness, width)
    .lineTo(0, width)
    .close()
    .extrude(total_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")