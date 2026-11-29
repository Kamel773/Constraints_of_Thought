import cadquery as cq
# Define dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create main rectangular block
result = cq.Workplane("XY").box(length, width, height)

# Corner positions (relative to center)
half_length = length / 2
half_width = width / 2
half_cutout = cutout_size / 2

corner_centers = [
    ( half_length - half_cutout,  half_width - half_cutout),
    (-half_length + half_cutout,  half_width - half_cutout),
    (-half_length + half_cutout, -half_width + half_cutout),
    ( half_length - half_cutout, -half_width + half_cutout)
]

# Cut square holes at each corner
for x, y in corner_centers:
    result = result.faces(">Z").workplane().center(x, y).rect(cutout_size, cutout_size).cutBlind(-height)

result.val().exportStl("MCTS_with_Const.stl")