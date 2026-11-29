import cadquery as cq

# Step 1: Create the main rectangular prism
length = 1.0
width = 0.1
height = 1.25
extrude_thickness = 0.01  # Slight extrusion, for visualization (optional)

# Create the base rectangle and extrude it to height + extra
prism = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height + extrude_thickness)
)

# Step 2: Create the rectangular hole
hole_length = 0.5
hole_width = width  # 0.1
hole_height = 0.075
bottom_padding = 0.25

# Calculate the z position for the hole (from base)
hole_z = bottom_padding  # Position the bottom of the hole 0.25 units from base

# Center the hole horizontally (along X)
hole_center_x = 0
# Centered along Y as width matches
hole_center_y = 0
# The hole's extrusion will start at hole_z and go up hole_height

prism_with_hole = (
    prism.faces("<Z")  # Select the bottom face
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(0, 0, hole_z))
    .rect(hole_length, hole_width)
    .cutBlind(hole_height)
)

# Step 3: Translate the structure slightly for better visualization
translated = prism_with_hole.translate((0.5, 0, 0.1))

# Export as STL
translated.val().exportStl("CoT.stl")
