import cadquery as cq

# Rectangle parameters
length = 0.9   # along X
width = 1.5    # along Y
height = 0.75  # extrusion height

# Hole parameters
diameter = 0.45
hole_offset = 0.075  # offset from center towards left (negative X)

# Create the base rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Calculate the X position of the hole (center shifted left)
hole_x = -hole_offset
hole_y = 0  # centered along Y

# Add the circular hole
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')  # Fixed: 'centerOfMass' -> 'CenterOfMass'
    .center(hole_x, hole_y)
    .hole(diameter)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
