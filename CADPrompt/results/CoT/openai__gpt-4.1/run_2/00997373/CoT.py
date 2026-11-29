import cadquery as cq

# Dimensions
length = 1.5           # X
width = 0.016304       # Y
height = 1.22283       # Z
hole_diameter = 0.130435
num_holes = 3
hole_spacing = 0.195652
first_hole_from_left = 0.433378

# Create base box
result = cq.Workplane("XY").box(length, width, height)

# Calculate positions of holes (along Z axis)
hole_centers_z = [
    -height/2 + first_hole_from_left + i*hole_spacing for i in range(num_holes)
]
# Holes are centered along width (Y), and positioned towards one side (along X, let's use the left/X- side)
hole_x = -length/2 + hole_diameter/2 + 0.01  # Slightly inset from the left edge for practical purposes
hole_y = 0  # Centered through width

# Drill holes
for zc in hole_centers_z:
    result = result.faces(">X").workplane(centerOption="CenterOfMass").transformed(offset=(0, hole_y, zc - height/2)).hole(hole_diameter)

# Export as STL
result.val().exportStl("CoT.stl")
