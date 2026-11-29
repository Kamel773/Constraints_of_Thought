import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_x = 0.263507
inset_y = 0.219429

# Create the base box
result = cq.Workplane("XY").box(length, width, height)

# Z coordinate for the holes (on the top face)
hole_z = height / 2  # Top face is at +height/2 in local coordinates

# X/Y coordinates for the four holes (relative to center)
hole_positions = [
    # (X, Y)
    ( (length/2 - inset_x),  (width/2 - inset_y)),   # Top right
    (-(length/2 - inset_x),  (width/2 - inset_y)),   # Top left
    ( (length/2 - inset_x), -(width/2 - inset_y)),   # Bottom right
    (-(length/2 - inset_x),-(width/2 - inset_y)),    # Bottom left
]

# Drill the holes from the top face
top_face = result.faces('>Z')
for (x, y) in hole_positions:
    top_face = top_face.workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(hole_dia)

# Export as STL
final = top_face.val()
final.exportStl("ToT.stl")