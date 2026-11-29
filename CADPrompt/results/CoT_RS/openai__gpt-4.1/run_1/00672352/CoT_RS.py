import cadquery as cq

# Define dimensions
length = 0.75         # X direction
width = 0.375         # Y direction
height = 0.015611     # Z direction
hole_dia = 0.09375
hole_pad = 0.015625

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate center of the hole relative to the rectangle center
hole_x = (length / 2) - hole_pad
hole_y = (width / 2) - hole_pad
hole_z = height / 2  # To position hole through the full height

# Add hole in the top right corner
result = (
    result.faces("+Z")
          .workplane(centerOption="CenterOfMass")
          .pushPoints([(hole_x, hole_y)])
          .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
