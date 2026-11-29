import cadquery as cq

# Dimensions
dx = 1.5          # length (X)
dy = 1.02857      # width (Y)
dz = 0.17143      # height (Z)
hole_dia = 0.095635
inset_x = 0.263507
inset_y = 0.219429

# Create rectangular prism
result = (
    cq.Workplane("XY")
    .box(dx, dy, dz)
)

# Z coordinate for hole placement (top face)
hole_z = dz/2  # top surface from center

# Corner positions (relative to center)
hole_positions = [
    (( dx/2 - inset_x),  ( dy/2 - inset_y)),  # Top right
    ((-dx/2 + inset_x),  ( dy/2 - inset_y)),  # Top left
    ((-dx/2 + inset_x), (-dy/2 + inset_y)),  # Bottom left
    (( dx/2 - inset_x), (-dy/2 + inset_y)),  # Bottom right
]

# Drill holes
result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

# Export the STL
result.val().exportStl("CoT_RS.stl")
