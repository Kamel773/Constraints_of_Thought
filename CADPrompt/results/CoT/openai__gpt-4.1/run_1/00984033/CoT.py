import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
dia = 0.301003
hole_spacing = dia + 0.050167
hole_offset_left = 0.446488
hole_offset_top = 0.050167

# The plate will be created lying flat at Z=0 (XY plane)
plate = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, True, False))
)

# Calculate Y position for holes (since plate is centered in Y, width/2 is the top edge)
hole_y = width / 2
# Z position for holes (since plate is at Z=0, top edge is at height)
hole_z = height - hole_offset_top

# Create holes along X (length), starting at offset from left edge
for i in range(3):
    hole_x = hole_offset_left + i * hole_spacing
    plate = (
        plate.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(hole_x, hole_y)])
        .hole(dia)
    )

# Rotate the final part 180 degrees about Z-axis
plate = plate.rotate((0,0,0), (0,0,1), 180)

# Export as STL
plate.val().exportStl("CoT.stl")
