import cadquery as cq

# Rectangle dimensions
length = 0.9   # X direction
width = 1.5    # Y direction
height = 0.75  # Z direction

# Circle (hole) parameters
diameter = 0.45
radius = diameter / 2

# Offset for hole from center towards left (negative X)
offset = -0.075

# Create the box
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    .faces('>Z').workplane()
    .center(offset, 0)
    .hole(diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")