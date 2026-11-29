import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_x = 0.263507
inset_y = 0.219429

# Create the base rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Calculate the Z position for holes (top face)
hole_z = height / 2  # since box is centered on XY, top face at +height/2

# Positions for the four holes (relative to center)
hole_positions = [
    (( length/2 - inset_x),  ( width/2 - inset_y)),  # Top Right
    (-(length/2 - inset_x),  ( width/2 - inset_y)),  # Top Left
    (( length/2 - inset_x), -(width/2 - inset_y)),   # Bottom Right
    (-(length/2 - inset_x), -(width/2 - inset_y)),   # Bottom Left
]

# Drill the four holes
for x, y in hole_positions:
    result = (
        result.faces('>Z').workplane(centerOption='CenterOfMass')
        .pushPoints([(x, y)])
        .hole(hole_dia)
    )

# Export to STL
result.val().exportStl("CoT.stl")
