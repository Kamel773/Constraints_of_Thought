import cadquery as cq

length = 0.333015
width = 0.908225
height = 0.006055
cutout = 0.090822

result = cq.Workplane('XY').box(length, width, height)
x_off = (length - cutout) / 2
y_off = (width - cutout) / 2

for sign_x, sign_y in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
    result = result.faces('>Z').workplane().transformed(offset=(sign_x * x_off, sign_y * y_off, 0)).rect(cutout, cutout).cutBlind(-height)

result.val().exportStl('CoV.stl')