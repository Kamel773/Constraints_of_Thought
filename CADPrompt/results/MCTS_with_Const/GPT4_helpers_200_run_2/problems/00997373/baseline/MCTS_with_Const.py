import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
num_holes = 3
hole_spacing = 0.195652
hole_start_y = 0.433378

# Create base solid
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# Calculate positions for holes
# Box center is at (0,0,0), its faces span from -length/2 to +length/2, etc.
hole_x = -length/2 + hole_start_y
hole_y = 0  # Centered in width
hole_z_start = -height/2 + (hole_diameter/2)

# Because holes aligned along height (Y axis in this context is width, Z is height)
hole_centers = [
    (hole_x, hole_y, -height/2 + hole_start_y + i*hole_spacing)
    for i in range(num_holes)
]

# Cut holes through width (Y axis)
for cx, cy, cz in hole_centers:
    result = result.faces(">Y").workplane(centerOption="CenterOfMass").center(cx, cz).hole(hole_diameter)

result.val().exportStl("MCTS_with_Const.stl")