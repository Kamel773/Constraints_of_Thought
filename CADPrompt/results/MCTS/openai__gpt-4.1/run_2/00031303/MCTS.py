import cadquery as cq

# Parameters
rect_len = 0.75  # length (vertical direction)
rect_wid = 0.75  # width (horizontal direction)
semi_diam = 0.75  # diameter of bottom semi-circle
thickness = 0.16071  # extrusion height
hole_diam = semi_diam / 4  # 0.1875
hole_diam = 0.267857  # override as given in description

# 1. Sketch rectangle on XY plane, bottom at y=0
#    We'll place the rectangle so its bottom is at y=0, top at y=rect_len
#    X spans from -rect_wid/2 to +rect_wid/2
rect = (
    cq.Workplane("XY")
    .moveTo(-rect_wid/2, 0)
    .lineTo(rect_wid/2, 0)
    .lineTo(rect_wid/2, rect_len)
    .lineTo(-rect_wid/2, rect_len)
    .close()
)

# 2. Add semi-circle to the bottom edge
u_shape = (
    rect
    .moveTo(rect_wid/2, 0)  # move to right corner of bottom edge
    .radiusArc((0, -semi_diam/2), semi_diam/2)  # arc to center bottom
    .radiusArc((-rect_wid/2, 0), semi_diam/2)   # arc to left corner
    .close()
)

# 3. Extrude to thickness
solid = u_shape.extrude(thickness)

# 4. Cut circular hole at center of semi-circle
#    Center of semi-circle is at (0, -semi_diam/2)
hole_center = (0, -semi_diam/2, thickness/2)
solid = (
    solid.faces("<Z").workplane(centerOption="CenterOfMass")
    .center(0, -semi_diam/2)
    .hole(hole_diam, depth=thickness)
)

# Export
solid.val().exportStl("MCTS.stl")