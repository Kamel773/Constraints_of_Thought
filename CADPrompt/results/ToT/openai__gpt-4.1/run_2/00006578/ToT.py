import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_x = 0.263507  # along length
inset_y = 0.219429  # along width

# Create base
part = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Calculate hole positions (top face, Z = +height/2)
hole_z = height / 2  # holes on top face

# Corner offsets from center (since box is centered)
x_left = -length / 2 + inset_x
x_right = length / 2 - inset_x
y_front = -width / 2 + inset_y
y_back = width / 2 - inset_y

# List of 4 corner positions
hole_positions = [
    (x_left, y_front),   # bottom left (looking from above)
    (x_left, y_back),    # top left
    (x_right, y_front),  # bottom right
    (x_right, y_back),   # top right
]

# Drill holes from top face down
for (x, y) in hole_positions:
    part = part.faces("+Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_dia)

# Export to STL
part.val().exportStl("ToT.stl")