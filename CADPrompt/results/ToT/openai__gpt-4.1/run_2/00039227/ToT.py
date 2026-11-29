import cadquery as cq

# Parameters
diameter = 1.27949
height = 1  # Default height, can be changed as needed
rect_length = 0.787604
rect_width = 0.506095

# Create the cylinder
cyl = cq.Workplane("XY").circle(diameter/2).extrude(height)

# Create the rectangle cutout
doc = (
    cyl
    .faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .rect(rect_length, rect_width)
    .cutBlind(-height)
)

# Export to STL
doc.val().exportStl("ToT.stl")