import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
holes_count = 3
hole_spacing = 0.195652
first_hole_offset = 0.433378

# Create base box
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# Calculate X (length) position for holes: first hole is offset from left edge
# Box is centered, so left edge X = -length/2
hole_x = -length/2 + first_hole_offset
# Y is centered through width
hole_y = 0
# Holes aligned along Z (height), center-to-center spacing
first_hole_z = -height/2 + hole_diameter/2 + 0.01  # Slight clearance from bottom if needed
holes_z = [first_hole_z + i * hole_spacing for i in range(holes_count)]

# Drill holes
for z in holes_z:
    result = result.faces(">Y").workplane(centerOption="CenterOfMass").pushPoints([(hole_x, z)]).hole(hole_diameter)

# Export as STL
result.val().exportStl("CoT.stl")
