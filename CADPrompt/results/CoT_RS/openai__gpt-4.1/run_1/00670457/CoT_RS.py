import cadquery as cq

# Dimensions
rect_length = 0.120604  # Long side
rect_width = 0.051687   # Short side (used for base of trapezium)
extrude_height = 0.75

# Trapezium dimensions
trap_base = rect_width                # Base attached to rectangle
trap_top = rect_width * 0.5           # Top edge is half the base (isosceles)
trap_height = rect_width * 0.6        # Some reasonable value for height

# Trapezium corner points relative to rectangle right edge
# The base of the trapezium starts at the right edge of the rectangle
# All points will be in the XY plane
x0 = rect_length/2

offset = (trap_top - trap_base)/2
trap_pts = [
    (x0,          -rect_width/2),                             # base lower (right edge, bottom)
    (x0,           rect_width/2),                             # base upper (right edge, top)
    (x0 + offset,  rect_width/2 + trap_height),               # top upper (shift out and up)
    (x0 - offset, -rect_width/2 + trap_height)                # top lower (shift in and up)
]

# Create the shapes
rect_wire = cq.Workplane("XY").rect(rect_length, rect_width).wire()
trap_wire = cq.Workplane("XY").polyline(trap_pts).close().wire()

# Combine the two wires into a single face
combined_wire = rect_wire.add(trap_wire)
combined_face = combined_wire.close().faces().val()

# Extrude the combined profile
combined_solid = cq.Workplane("XY").add(combined_face).extrude(extrude_height)

# Export to STL
combined_solid.val().exportStl("CoT_RS.stl")
