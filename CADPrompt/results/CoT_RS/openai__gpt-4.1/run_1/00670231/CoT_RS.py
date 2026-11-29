import cadquery as cq

# Rectangle dimensions
length = 0.9  # along X
width = 1.5   # along Y
height = 0.75 # extrusion

# Hole parameters
hole_diameter = 0.45
hole_offset = 0.075  # offset from center towards the left (negative X)

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate the X position for the hole (center minus offset)
hole_x = -hole_offset
hole_y = 0.0

# Add the hole
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
