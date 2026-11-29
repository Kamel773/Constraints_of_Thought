import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_length = 0.263507
inset_width = 0.219429

# Create the base rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Hole positions (relative to center)
hole_positions = [
    # (x, y)
    ( (length/2 - inset_length),  (width/2 - inset_width)),   # Top-right
    (-(length/2 - inset_length),  (width/2 - inset_width)),   # Top-left
    ( (length/2 - inset_length), -(width/2 - inset_width)),   # Bottom-right
    (-(length/2 - inset_length), -(width/2 - inset_width)),   # Bottom-left
]

# Drill holes from the top face
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

# Export to STL
result.val().exportStl("ToT.stl")