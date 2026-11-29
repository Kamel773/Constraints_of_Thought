import cadquery as cq
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822
main = cq.Workplane("XY").box(length, width, height)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)
corner_centers = [
    ( x_offset,  y_offset),
    (-x_offset,  y_offset),
    (-x_offset, -y_offset),
    ( x_offset, -y_offset)
]
result = main
for (x, y) in corner_centers:
    result = result.faces("<Z").workplane(origin=(x, y, -height/2)).rect(cutout_size, cutout_size).cutBlind(height)
result.val().exportStl("MCTS_with_Const.stl")