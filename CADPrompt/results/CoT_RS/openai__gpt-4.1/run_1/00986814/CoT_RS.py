import cadquery as cq

# Parameters
g_length = 0.25  # length of rectangle
w_width = 0.75   # width of rectangle
h_height = 0.02  # height of rectangle
cyl_dia = 0.07   # diameter of cylinders
cyl_rad = cyl_dia / 2
cyl_height = 0.04 # height of cylinders
cyl_spacing = 0.01  # small gap between the two cylinders

# Start with the rectangle base
result = (
    cq.Workplane("XY")
    .rect(w_width, g_length)
    .extrude(h_height)
)

# Positioning the two cylinders on one end (short edge, centered on width)
# Place them near one of the short edges (let's pick -g_length/2 side)
# Center the two cylinders on the width, with a small gap between

# Calculate center positions for the two cylinders
cyl_total_width = 2*cyl_rad + cyl_spacing
first_cyl_center = -cyl_total_width/2 + cyl_rad
second_cyl_center = cyl_total_width/2 - cyl_rad

# Draw the two cylinders as circles on the top face at one end
result = (
    result
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, -g_length/2 + cyl_rad + 0.01, 0)) # Slight offset from edge to avoid overhang
    .pushPoints([
        (first_cyl_center, 0),
        (second_cyl_center, 0)
    ])
    .circle(cyl_rad)
    .extrude(cyl_height)
)

result.val().exportStl("CoT_RS.stl")