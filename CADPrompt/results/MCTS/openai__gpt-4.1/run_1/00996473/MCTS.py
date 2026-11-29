import cadquery as cq

# Rectangle dimensions
length = 1.5
width = 0.40625
height = 0.023438

# Hole parameters
hole_dia = 0.046875

# Padding values
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Calculate hole positions
# Rectangle's center is at (0, 0) on the XY plane

# Hole 1: Centered along width, near one end ("front" end)
hole1_x = -length / 2 + side_padding
hole1_y = 0

# Holes 2 and 3: Near the opposite ("back") end, symmetric about width axis
hole2_x = length / 2 - right_padding
hole3_x = length / 2 - left_padding
hole2_y = -width / 2 + width_padding
hole3_y = width / 2 - width_padding

# Build the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut the three holes
hole_positions = [
    (hole1_x, hole1_y),
    (hole2_x, hole2_y),
    (hole3_x, hole3_y)
]

# FIX: Remove invalid centerOption argument
result = (
    result.faces("+Z")
    .workplane()  # Use default centerOption
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

# Move the part so the base is at Z=0 (centered at Z=height/2)
result = result.translate((0, 0, height / 2))

# Export as STL
result.val().exportStl("MCTS.stl")