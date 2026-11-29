import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Create the base rectangle and extrude
part = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate Z position for holes (centered vertically in the part)
hole_z = height / 2

# Hole 1: Centered along width, near one end (left)
hole1_x = -length / 2 + left_padding
hole1_y = 0

# Holes 2 and 3: Symmetrical near the opposite end (right), offset along width
hole23_x = length / 2 - right_padding
hole2_y = width / 2 - width_padding
hole3_y = -width / 2 + width_padding

# Drill holes
part = (
    part.faces(">Z").workplane(centerOption='CenterOfMass', offset=-height/2)
    .pushPoints([
        (hole1_x, hole1_y),
        (hole23_x, hole2_y),
        (hole23_x, hole3_y)
    ])
    .hole(hole_dia)
)

# Move the part so its base aligns with Z=0
part = part.translate((0, 0, height / 2))

# Export to STL
part.val().exportStl("CoT.stl")
