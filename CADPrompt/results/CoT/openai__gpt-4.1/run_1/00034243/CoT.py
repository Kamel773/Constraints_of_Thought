import cadquery as cq

# Main cylinder parameters
diameter_main = 1.5
radius_main = diameter_main / 2
height_main = 0.1

# Hole parameters
diameter_hole = 0.1124
radius_hole = diameter_hole / 2
padding = 0.041187

# Calculate hole offset from center
hole_offset = (radius_main - radius_hole) - padding

# Square layout offsets (before rotation)
offsets = [
    ( hole_offset,  hole_offset),
    ( hole_offset, -hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset)
]

# Create the main cylinder
result = cq.Workplane("XY").circle(radius_main).extrude(height_main)

# Create holes
for (x, y) in offsets:
    result = result.faces('>Z').workplane().pushPoints([(x, y)]).hole(diameter_hole, height_main + 0.01)  # Slightly longer to ensure through

# Rotate the square of holes by 45 degrees about Z (to align diagonally)
result = result.rotate((0, 0, 0), (0, 0, 1), 45)

# Rotate the part 90 degrees around the Y axis
result = result.rotate((0, 0, 0), (0, 1, 0), 90)

# Centering the part in 3D space (so that its center is at the origin)
# After the rotation, the cylinder axis is along X. Move it so the center is at (0,0,0)
result = result.translate((height_main/2, 0, 0))

# Export to STL
result.val().exportStl("CoT.stl")
