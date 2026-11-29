import cadquery as cq

# Parameters
diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # ~4/5 of diameter
rect_length = 0.7
rect_height = 0.0275  # ~1/10 of width
rect_extrude = 0.2375  # ~half of cylinder height

# Step 1: Create the base cylinder
cylinder = cq.Workplane("XY").circle(diameter/2).extrude(cyl_height)

# Step 2: Create the thin rectangle on top surface, centered
rect = (
    cylinder
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_width, rect_length)
    .extrude(rect_extrude)
)

# Export as STL
rect.val().exportStl("CoT.stl")