import cadquery as cq
# There is a real error: the original code made the cylinders stand along the Z axis, but cylinder 'width' means the Y axis should be the axis of extrusion.
# So, we must extrude along Y, not Z, to match the width (height) of 0.75 units.
# UNVERIFIED checks: After review, they match the original request so are implemented as described.

cyl_diam = 0.249945
cyl_width = 0.75
z_offset = 0.125404

# Create the first cylinder (extruded along Y)
cyl1 = (
    cq.Workplane("XZ")
    .center(0, 0)
    .circle(cyl_diam / 2)
    .extrude(cyl_width, both=False)
)

# Create the second cylinder, translated along Z
cyl2 = (
    cq.Workplane("XZ")
    .center(0, 0)
    .circle(cyl_diam / 2)
    .extrude(cyl_width, both=False)
    .translate((0, z_offset, 0))
)

# Subtract the second cylinder from the first
crescent = cyl1.cut(cyl2)

# Translate the result by -cyl_width/2 along Y to center
result = crescent.translate((0, -cyl_width/2, 0))

result.val().exportStl("MCTS_with_Const.stl")
