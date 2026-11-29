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
    cq.Workplane("XY")
    .box(length, width, height)
)

# Calculate hole positions (relative to center)
hole_positions = [
    # (x, y) for each corner
    ( (length/2 - inset_x),  (width/2 - inset_y)),  # Top right
    (-(length/2 - inset_x),  (width/2 - inset_y)),  # Top left
    (-(length/2 - inset_x), -(width/2 - inset_y)),  # Bottom left
    ( (length/2 - inset_x), -(width/2 - inset_y)),  # Bottom right
]

# Drill the holes from the top face
top_face_z = height / 2
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
