import cadquery as cq

# Parameters
dx = 0.75          # length (X)
dy = 0.375         # width (Y)
dz = 0.015611      # height (Z)
hole_dia = 0.09375
padding = 0.015625

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(dz)
)

# Calculate hole center position relative to rectangle center
hole_x = (dx / 2) - padding
hole_y = (dy / 2) - padding

# Add hole in top right corner
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(hole_x, hole_y)])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("ToT.stl")