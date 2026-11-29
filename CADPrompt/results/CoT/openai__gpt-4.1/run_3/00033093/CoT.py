import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
dia = 0.072899
radius = dia / 2

# Hole positions
# Left hole: 0.252909 from left edge
# Right hole: 0.127776 from right edge
# Both holes: 0.595655 from top of rectangle

# The plate is centered at (0,0) in the XY-plane, extruded along Z
# So, left edge is at x = -length/2, right edge at x = +length/2
# Top edge is at y = +width/2, bottom at y = -width/2

left_hole_x = -length/2 + 0.252909
right_hole_x = length/2 - 0.127776
hole_y = width/2 - 0.595655

# Start modeling
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    .faces(">Z")
    .workplane()
    .pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)])
    .hole(dia)
)

# Export as STL
result.val().exportStl("CoT.stl")