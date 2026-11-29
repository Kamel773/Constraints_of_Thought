import cadquery as cq

# Rectangle base dimensions
length = 0.25
width = 0.75
height = 0.02

# Cylinder dimensions
cyl_dia = 0.07
cyl_rad = cyl_dia / 2
cyl_height = 0.04

# Compute positions for cylinders: place them side by side on one end
# Place both cylinders centered along X at one end (Y = -(width/2) + cyl_rad + gap)
# Small gap between cylinders so they are 'next to each other' but not overlapping
# Place them at the end along X = -(length/2) + cyl_rad + margin
margin = 0.01  # Small margin from the edge
center_x = -length/2 + cyl_rad + margin

gap = 0.01
first_cyl_center = (center_x, - (cyl_rad + gap/2))
second_cyl_center = (center_x, cyl_rad + gap/2)

# 1. Sketch rectangle and extrude
result = cq.Workplane("XY").rect(length, width).extrude(height)

# 2. Select top face
top_face = result.faces(">Z")

# 3. Sketch two circles on the top face and extrude
result = top_face.workplane()
result = result.pushPoints([first_cyl_center, second_cyl_center])
result = result.circle(cyl_rad).extrude(cyl_height)

# Export the solid
result.val().exportStl("MCTS_with_CoT.stl")