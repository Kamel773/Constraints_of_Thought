import cadquery as cq

# Rectangle dimensions
length = 0.25
width = 0.75
height = 0.02

# Cylinder dimensions
cyl_dia = 0.07
cyl_rad = cyl_dia / 2
cyl_height = 0.04

# Distance from edge for cylinder centers
cyl_edge_offset = 0.04  # distance from end face to cylinder center
cyl_spacing = cyl_dia + 0.01  # spacing between centers

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate y-coordinates for two cylinders (side by side, centered along width)
cyl1_y = -cyl_rad - 0.005  # shift a bit to not touch the edge
cyl2_y = cyl_rad + 0.005

# x-coordinate: one end of the rectangle
cyl_x = -length/2 + cyl_edge_offset

# Add two cylinders on one end of the rectangle
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(cyl_x, cyl1_y), (cyl_x, cyl2_y)])
    .circle(cyl_rad)
    .extrude(cyl_height)
)

# Export to STL
result.val().exportStl("CoT.stl")