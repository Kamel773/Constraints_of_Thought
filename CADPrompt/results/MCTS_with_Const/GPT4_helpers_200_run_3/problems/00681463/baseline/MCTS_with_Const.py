import cadquery as cq

length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.0015

result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

bb = result.val().BoundingBox()
if not (
    abs(bb.xlen - length) < 1e-6 and
    abs(bb.ylen - width) < 1e-6 and
    abs(bb.zlen - height) < 1e-6
):
    raise ValueError("Bounding box dimensions do not match the specified values.")

result = result.edges("|X").fillet(fillet_radius)

result.val().exportStl("MCTS_with_Const.stl")