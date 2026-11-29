import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_x = 0.263507
inset_y = 0.219429

# Create base rectangular prism
result = (
    cq.Workplane('XY')
    .box(length, width, height)
)

# Calculate z position for holes (top face)
hole_z = height / 2

# Corner positions (relative to center)
hole_positions = [
    # (+x, +y)
    ( length/2 - inset_x,  width/2 - inset_y),
    # (-x, +y)
    (-length/2 + inset_x,  width/2 - inset_y),
    # (-x, -y)
    (-length/2 + inset_x, -width/2 + inset_y),
    # (+x, -y)
    ( length/2 - inset_x, -width/2 + inset_y),
]

# Drill the holes
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT.stl")
