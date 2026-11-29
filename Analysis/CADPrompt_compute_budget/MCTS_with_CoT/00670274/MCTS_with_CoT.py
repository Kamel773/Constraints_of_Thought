import cadquery as cq
dx = 0.333015
dy = 0.908225
dz = 0.006055
cutout_size = 0.090822
result = cq.Workplane('XY').rect(dx, dy).extrude(dz)
x_off = dx/2 - cutout_size/2
y_off = dy/2 - cutout_size/2
cutout_centers = [
    (x_off, y_off),
    (-x_off, y_off),
    (-x_off, -y_off),
    (x_off, -y_off)
]
for (x, y) in cutout_centers:
    result = result.faces('>Z').workplane().center(x, y).rect(cutout_size, cutout_size).cutBlind(-dz)
result.val().exportStl("MCTS_with_CoT.stl")