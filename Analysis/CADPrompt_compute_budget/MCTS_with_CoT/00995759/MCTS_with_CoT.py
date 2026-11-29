import cadquery as cq

# Step 1: Sketch the base rectangle on the XY plane
length = 0.75
width = 0.5
height = 0.375
semi_diameter = 0.5357

# Create base rectangle
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Create semi-circular cutout on one of the longer side faces (length side)
# We'll pick the face at X = -length/2 (the 'left' face)
# The face's bottom edge is at Z = 0
# The semi-circle's flat edge must be aligned with Z = 0 (bottom of the face), centered vertically across the width

# Move to the left face (X = -length/2)
face = result.faces("<X").workplane(centerOption="CenterOfBoundBox")
# The face's size is width (Y) x height (Z), origin at face center
# The 2D sketch origin is at (0,0) at the center of the face, so to align the flat edge of the semi-circle with the bottom edge (Z = -height/2),
# and center it along Y (width), we move the center of the semi-circle up by semi_diameter/2 from the bottom edge
semi_radius = semi_diameter / 2
center_y = 0
center_z = -height/2 + semi_radius

# On this face, +Y is 'up', +Z is 'out' from the base, but the workplane's plane is Y (horizontal) and Z (vertical),
# so we move (center_y, center_z)
result = face.center(center_y, center_z).radiusArc((semi_radius, 0), semi_radius).lineTo(-semi_radius, 0).close().cutBlind(-semi_radius * 2)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")