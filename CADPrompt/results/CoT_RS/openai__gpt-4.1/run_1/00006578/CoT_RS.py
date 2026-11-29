import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_diameter = 0.095635
inset_length = 0.263507
inset_width = 0.219429

# Create the rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Calculate Z position for holes (top face)
hole_z = height / 2  # Since box is centered at origin, top face is at +height/2

# Hole positions (relative to box center)
hole_positions = [
    # (X, Y)
    ( (length/2 - inset_length),  (width/2 - inset_width)),   # Top right
    (-(length/2 - inset_length),  (width/2 - inset_width)),   # Top left
    ( (length/2 - inset_length), -(width/2 - inset_width)),   # Bottom right
    (-(length/2 - inset_length), -(width/2 - inset_width)),   # Bottom left
]

# Drill holes at specified positions
for x, y in hole_positions:
    result = (
        result.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .pushPoints([(x, y)])
        .hole(hole_diameter)
    )

# Export to STL
result.val().exportStl("CoT_RS.stl")
