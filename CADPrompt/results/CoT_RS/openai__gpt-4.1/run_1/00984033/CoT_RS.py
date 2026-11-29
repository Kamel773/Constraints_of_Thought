import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
num_holes = 3
hole_offset_from_left = 0.446488
hole_offset_from_top = 0.050167
hole_spacing = hole_diameter + 0.050167

# Create the plate (rectangle lying in XY, thickness along Z)
plate = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Compute Y coordinate for holes (near the top edge)
# Plate's local origin is at center, with Z=0 at bottom
# Top edge Y: +width/2; move down by offset
hole_y = (width / 2) - hole_offset_from_top
# Z coordinate for holes: through the plate
hole_z = height / 2  # middle of plate thickness

# First hole's X position
hole_x0 = (-length / 2) + hole_offset_from_left

# Generate all hole positions
hole_centers = [
    (hole_x0 + i * hole_spacing, hole_y)
    for i in range(num_holes)
]

# Cut the holes
result = plate
for x, y in hole_centers:
    result = result.faces('>Z').workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_diameter)

# Rotate 180 degrees around Z-axis
result = result.rotate((0,0,0), (0,0,1), 180)

# Export to STL
result.val().exportStl("CoT_RS.stl")
