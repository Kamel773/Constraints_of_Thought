import cadquery as cq

# Dimensions
length = 0.9    # along X
width = 1.5     # along Y
height = 0.75   # extrusion height
hole_dia = 0.45
hole_offset = 0.075  # offset from center towards left (negative X)

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate the X position for the hole: center minus offset (moves left)
hole_x = -hole_offset
hole_y = 0  # centered in Y

# Add the circular hole
result = (
    result.faces(">Z")
    .workplane()  # Removed invalid centerOption argument
    .center(hole_x, hole_y)
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
