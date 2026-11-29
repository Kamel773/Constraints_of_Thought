import cadquery as cq

# Parameters
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_spacing = 0.195652
first_hole_offset = 0.433378
num_holes = 3

# Create main block
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Calculate hole positions
hole_x = -length / 2 + first_hole_offset
hole_y = 0  # Centered in width
hole_z0 = height / 2  # First hole is at middle of height (since box is bottom at Z=0, top at Z=height)

# The holes are aligned along the height (Z axis), spaced by hole_spacing
hole_centers = [(hole_x, hole_y, height - (hole_spacing * i) - hole_diameter/2) for i in range(num_holes)]

for center in hole_centers:
    result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(center[0], center[1]).transformed(offset=(0,0,-(height-center[2]))).hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")