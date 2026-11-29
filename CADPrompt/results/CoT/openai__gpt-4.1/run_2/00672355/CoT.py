import cadquery as cq

# Parameters
diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # ~4/5 of diameter
rect_length = 0.7
rect_height = 0.0275  # ~1/10th of rect width
rect_extrude = 0.2375  # ~half of cyl height

# Step 1: Create cylinder
model = cq.Workplane("XY").circle(diameter/2).extrude(cyl_height)

# Step 2: Create thin rectangle centered on top
model = (
    model
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(rect_width, rect_length, forConstruction=False)
    .extrude(rect_extrude)
)

# Export the result
model.val().exportStl("CoT.stl")
