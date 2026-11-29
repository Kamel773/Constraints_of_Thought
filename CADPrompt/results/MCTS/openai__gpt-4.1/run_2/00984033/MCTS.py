import cadquery as cq

# Parameters
length = 1.5
width = 0.017559
height = 0.546823
hole_diam = 0.301003
num_holes = 3
hole_spacing = hole_diam + 0.050167  # 0.35117
hole_offset_x = 0.446488
hole_offset_y = 0.050167

# Create base plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate Y position for holes (from center)
y_top_edge = width / 2
hole_center_y = y_top_edge - hole_offset_y  # Since center is at width/2, subtract offset from top

# Generate X positions for holes
hole_centers_x = [
    -length/2 + hole_offset_x + i*hole_spacing
    for i in range(num_holes)
]

# Drill holes
result = plate
for x in hole_centers_x:
    result = (
        result.faces('>Z')
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, hole_center_y)])
        .hole(hole_diam)
    )

# Rotate 180 degrees around Z-axis
result = result.rotate((0,0,0), (0,0,1), 180)

# Export to STL
result.val().exportStl("MCTS.stl")