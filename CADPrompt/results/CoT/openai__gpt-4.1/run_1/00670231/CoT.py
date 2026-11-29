import cadquery as cq

# Rectangle parameters
length = 0.9      # along X
width = 1.5       # along Y
height = 0.75     # extrusion height

# Hole parameters
diameter = 0.45
hole_offset = 0.075  # offset from center towards left (negative X)

# Calculate hole center position
# Center of rectangle is (0, 0), so offset is (-hole_offset, 0)
hole_center_x = -hole_offset
hole_center_y = 0

# Build the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut the hole
result = (
    result
    .faces("<Z")  # Select the bottom face
    .workplane(centerOption="CenterOfMass")
    .center(hole_center_x, hole_center_y)
    .hole(diameter)
)

# Export to STL
result.val().exportStl("CoT.stl")
