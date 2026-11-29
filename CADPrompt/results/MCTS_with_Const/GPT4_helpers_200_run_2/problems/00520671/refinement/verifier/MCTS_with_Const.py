import cadquery as cq

# The previous code extruded the base cylinder to 0.06, but the measured height was higher, likely because the second (taller) cylinder was unioned on top. To ensure the base is only 0.06 units high, and the second cylinder sits atop (for a total height of 0.06+0.375=0.435 at center), we keep the base at 0.06 and create the second cylinder on top explicitly.

# Base cylinder: diameter 1.5, height 0.06
base_diam = 1.5
base_height = 0.06
base = cq.Workplane('XY').circle(base_diam/2).extrude(base_height)

# Second cylinder: diameter 0.75, height 0.375, centered on top
sec_diam = 0.75
sec_height = 0.375
sec_cyl = (
    cq.Workplane('XY')
    .circle(sec_diam/2)
    .extrude(sec_height)
    .translate((0, 0, base_height))
)

# Rectangle cut parameters
rect_length = 0.21   # along X (radially outward)
rect_width = 0.45    # along Y
rect_height = base_height + 0.01  # cut through base, 0.07 tall
padding = 0.12

# Find left face X of rectangle (distance from center): base edge is at +0.75 (1.5/2), so left face is at (0.75 - 0.12 - 0.21) = 0.42.
# So center is at left face + rect_length/2 = 0.42 + 0.105 = 0.525
rect_center_x = ((base_diam/2) - padding - rect_length) + rect_length/2  # 0.75-0.12-0.21+0.105 = 0.525
rect_center_y = 0
rect_center_z = rect_height/2  # center in Z, so rectangle passes through base

rect_cut = (
    cq.Workplane('XY')
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Union base and second cylinder
result = base.union(sec_cyl)
# Cut the rectangle from the base (and any intersecting part of second cylinder)
result = result.cut(rect_cut)

result.val().exportStl("MCTS_with_Const.stl")
