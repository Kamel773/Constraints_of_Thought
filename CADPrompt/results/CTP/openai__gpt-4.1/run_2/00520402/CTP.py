import cadquery as cq

h = 0.75

d_outer = 0.078575

d_inner = 0.058318

d_cut = 0.078654

# The center() method expects only two arguments: x and y
# To position the cutting cylinder properly along Y and Z, use .workplane(offset)

main = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(h)
)

cut_cyl = (
    cq.Workplane('YZ')
    .center(h / 2, 0)   # center(x, y) on YZ plane (so h/2 along Y, 0 along Z)
    .circle(d_cut / 2)
    .extrude(0.1)
)

result = main.cut(cut_cyl)

result.val().exportStl('CTP.stl')