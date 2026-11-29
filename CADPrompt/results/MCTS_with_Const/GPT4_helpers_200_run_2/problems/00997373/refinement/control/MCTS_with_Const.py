import cadquery as cq

length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
num_holes = 3
hole_spacing = 0.195652
hole_start = 0.433378

# Create the base box, centered at (0,0,0)
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# Calculate X position for holes (distance from left edge)
hole_x = -length/2 + hole_start
# Y position is always 0 (centered in width)
# Z positions: spaced by hole_spacing, starting at hole_start from bottom (-height/2)
hole_centers = [
    (hole_x, 0, -height/2 + hole_start + i*hole_spacing)
    for i in range(num_holes)
]

for x, y, z in hole_centers:
    result = result.faces("<Y").workplane(centerOption="CenterOfMass").center(x, z).hole(hole_diameter)

result.val().exportStl("MCTS_with_Const.stl")
