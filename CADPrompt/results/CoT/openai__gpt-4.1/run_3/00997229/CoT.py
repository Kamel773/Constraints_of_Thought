import cadquery as cq

# Parameters
handle_length = 0.848067
handle_width = 0.197368
end1_diameter = 0.157782  # smaller circle
end2_diameter = 0.196626  # larger circle
extrude_thickness = 0.025  # Thickness of the wrench (arbitrary, adjust as needed)
hole_diameter = 0.094737

# Calculate centers of end circles
# Place the handle along the X axis, centered at origin
half_length = handle_length / 2
half_width = handle_width / 2

# The centers of the circular ends are at the extreme X ends
end1_center = (-half_length, 0)
end2_center = (half_length, 0)

# Start building the profile
sketch = (
    cq.Workplane("XY")
    # Draw rectangle for the handle
    .moveTo(end1_center[0], -half_width)
    .lineTo(end2_center[0], -half_width)
    .lineTo(end2_center[0], half_width)
    .lineTo(end1_center[0], half_width)
    .close()
    # Add circle at end 1 (smaller)
    .moveTo(*end1_center)
    .circle(end1_diameter / 2)
    # Add circle at end 2 (larger)
    .moveTo(*end2_center)
    .circle(end2_diameter / 2)
)

# Combine all shapes, then extrude
wrench = sketch.extrude(extrude_thickness)

# Cut holes in the ends
wrench = (
    wrench
    # Hole in end 1 (smaller circle)
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .pushPoints([end1_center, end2_center])
    .hole(hole_diameter)
)

# Export to STL
wrench.val().exportStl("CoT.stl")
