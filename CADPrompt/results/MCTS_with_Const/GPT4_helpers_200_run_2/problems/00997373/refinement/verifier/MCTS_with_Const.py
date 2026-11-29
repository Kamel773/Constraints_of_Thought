import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
num_holes = 3
hole_spacing = 0.195652
hole_start_from_left = 0.433378

# Base box centered at (0, 0, 0)
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# The left edge is at x = -length/2
# Holes are aligned along the height (z-axis), their x is fixed (offset from left), y is centered
hole_x = -length/2 + hole_start_from_left
hole_y = 0  # Centered through width
first_hole_z = -height/2 + hole_diameter/2  # But per request, holes are spaced along height, so base at -height/2
# Actually, the first hole's center is at z = -height/2 + first_offset, but the offset is for x (from left edge), not z. Holes are spaced along z (height).
# So, the spacing is along z. Let's set the first hole at the bottom (z = -height/2 + offset), and each next up by spacing.
first_hole_z = -height/2 + hole_start_from_left  # Since the offset is 0.433378 from left edge, but holes are to be aligned along height, so this should be along z
# But the request says: "aligned along the height of the rectangle, positioned towards one side"
# So, holes are at a fixed x (towards one side, at x = -length/2 + offset), y = 0, z = starts at -height/2 + first spacing
hole_centers = [
    (hole_x, hole_y, -height/2 + hole_start_from_left + i * hole_spacing)
    for i in range(num_holes)
]

# Drill holes through the width (y direction), centered in y, at each (x, y, z) center
for cx, cy, cz in hole_centers:
    # Create a workplane at (cx, cz) on the YZ face (width), drill through width
    result = result.faces("<Y").workplane(origin=(cx, -width/2, cz)).hole(hole_diameter, width + 1)

result.val().exportStl("MCTS_with_Const.stl")
