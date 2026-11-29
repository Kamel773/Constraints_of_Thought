import cadquery as cq

# Dimensions
cyl_diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # approx 4/5 of diameter
rect_length = 0.7
rect_height = 0.0275  # approx 1/10th of width
rect_extrude = 0.2375  # half cylinder height

# Create cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# On top face, add the centered rectangle and extrude
model = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_width, rect_length, centered=True)
    .extrude(rect_extrude)
)

# Export as STL
model.val().exportStl("CoT.stl")
