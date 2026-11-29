import cadquery as cq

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
rect_height = base_height + 0.01  # cut through base
padding = 0.12

# Calculate X position: right side of second cylinder, padding from outer edge of base
# Base edge: +0.75, second cylinder edge: +0.375
# Rectangle's left face should be: (base_diam/2) - padding - rect_length
x_left = (base_diam/2) - padding - rect_length
rect_center_x = x_left + rect_length/2
rect_center_y = 0
rect_center_z = rect_height/2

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
