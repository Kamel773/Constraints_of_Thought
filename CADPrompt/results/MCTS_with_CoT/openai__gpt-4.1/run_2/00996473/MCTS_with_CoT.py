import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
hole_radius = hole_diameter / 2
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Start with rectangle and extrude
part = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Calculate Z position for hole centers (through holes)
hole_z = 0  # Since holes go through

# Hole 1: near one end, centered on width (side_padding from end)
hole1_x = -length/2 + side_padding
hole1_y = 0

# Hole 2 and 3: near the opposite end, symmetric about width
# X: right end minus right_padding
hole23_x = length/2 - right_padding
hole2_y = width/2 - width_padding
hole3_y = -width/2 + width_padding

# Drill the three holes
part = (
    part
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .pushPoints([
        (hole1_x, hole1_y),               # First hole
        (hole23_x, hole2_y),              # Second hole
        (hole23_x, hole3_y)               # Third hole
    ])
    .hole(hole_diameter)
)

# Translate part so base is at Z=0
final_part = part.translate((0, 0, height/2))

final_part.val().exportStl("MCTS_with_CoT.stl")