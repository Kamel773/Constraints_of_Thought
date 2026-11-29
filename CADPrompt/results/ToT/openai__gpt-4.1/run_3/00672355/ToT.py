import cadquery as cq

# Parameters
diameter = 0.95
radius = diameter / 2
cyl_height = 0.475
rect_width = 0.76  # about 4/5 of diameter
rect_length = 0.7
rect_height = 0.0275  # about 1/10 of width
rect_extrude = 0.2375  # about half the height of the cylinder

# Create cylinder
result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(cyl_height)
)

# Add centered rectangle on top
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_width, rect_length)
    .extrude(rect_extrude)
)

# Export to STL
result.val().exportStl("ToT.stl")