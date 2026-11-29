import cadquery as cq

# Parameters
length = 0.75      # X-direction (long side)
width = 0.5        # Y-direction (short side)
height = 0.375     # Z-direction
semi_diameter = 0.5357
semi_radius = semi_diameter / 2

# Step 1: Sketch rectangle and extrude to height
box = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Prepare to cut the semi-circular cutout
# We'll cut from the long face (+X face)
# Center of the semi-circle on the long face:
# - The face is at X = +length/2
# - Y = 0 (centered), Z = height/2

# 'centerOption' should be 'CenterOfMass' or 'CenterOfBoundBox' or similar
cutout = (
    box.faces(">X").workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)  # Y = 0 (centered)
    .moveTo(0, 0)
    .radiusArc((0, semi_radius), semi_radius)
    .lineTo(0, -semi_radius)
    .close()
    .cutBlind(-length)
)

# Export the final solid
cutout.val().exportStl("Const.stl")