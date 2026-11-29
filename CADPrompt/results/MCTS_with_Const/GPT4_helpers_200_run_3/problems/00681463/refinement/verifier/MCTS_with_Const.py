import cadquery as cq

length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Fillet radius must be less than half the smallest dimension of the edge to be filleted.
# In this case, width is the smallest: 0.004152
# Half of width: 0.002076
# Fillet radius must be < 0.002076
safe_fillet_radius = min(fillet_radius, width / 2 - 1e-6)

result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

bb = result.val().BoundingBox()
if not (
    abs(bb.xlen - length) < 1e-6 and
    abs(bb.ylen - width) < 1e-6 and
    abs(bb.zlen - height) < 1e-6
):
    raise ValueError("Bounding box dimensions do not match the specified values.")

# Only fillet if the radius is positive and small enough
if safe_fillet_radius > 0:
    result = result.edges("|X").fillet(safe_fillet_radius)

result.val().exportStl("MCTS_with_Const.stl")
