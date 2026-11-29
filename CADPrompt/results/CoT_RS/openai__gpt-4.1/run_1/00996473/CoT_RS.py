import cadquery as cq

# Dimensions
dx = 1.5           # length (X)
dy = 0.40625       # width (Y)
dz = 0.023438      # height (Z)
hole_dia = 0.046875

# Padding values
side_pad = 0.048699
width_pad = 0.039062
left_pad = 0.242188
right_pad = 0.242228

# 1. Create the base rectangle
base = cq.Workplane("XY").rect(dx, dy).extrude(dz)

# 2. Calculate hole positions
# Hole 1: Centered along width, near one end (use side_pad for X, centered Y)
hole1_x = -dx/2 + side_pad + hole_dia/2
hole1_y = 0

# Holes 2 & 3: Symmetrical, near the opposite end
# X position: +dx/2 - side_pad - hole_dia/2
tail_x = dx/2 - side_pad - hole_dia/2
# Y positions: +dy/2 - width_pad - hole_dia/2, and -dy/2 + width_pad + hole_dia/2
top_y = dy/2 - width_pad - hole_dia/2
bot_y = -dy/2 + width_pad + hole_dia/2

# 3. Make the holes
result = (
    base
    .faces('>Z').workplane()
    .pushPoints([(hole1_x, hole1_y), (tail_x, top_y), (tail_x, bot_y)])
    .hole(hole_dia)
)

# 4. Translate so base is at Z=0
result = result.translate((0, 0, dz/2))

# 5. Export
result.val().exportStl("CoT_RS.stl")
