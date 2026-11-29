import cadquery as cq

# Parameters
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Step 1: Create the base rectangle and extrude
part = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Calculate hole positions
# Hole 1: centered along width, near one end (let's use the 'left' end)
hole1_x = -length/2 + left_padding
hole1_y = 0

# Hole 2 and 3: near opposite end, symmetrically placed along width
hole2_x = length/2 - right_padding
hole2_y = width/2 - width_padding

hole3_x = length/2 - right_padding
hole3_y = - (width/2 - width_padding)

# Step 3: Cut the holes
part = (
    part
    .faces('>Z')
    .workplane()
    .pushPoints([
        (hole1_x, hole1_y),
        (hole2_x, hole2_y),
        (hole3_x, hole3_y)
    ])
    .hole(hole_dia)
)

# Step 4: Translate the part up so base is at Z=0
part = part.translate((0, 0, height/2))

# Step 5: Export
part.val().exportStl("CoT_RS.stl")
