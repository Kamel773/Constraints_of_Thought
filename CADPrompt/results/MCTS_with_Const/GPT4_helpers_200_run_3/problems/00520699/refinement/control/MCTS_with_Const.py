import cadquery as cq
# The checker feedback indicates the following corrections:
# 1. The cylinder height was measured as 0.150036 instead of 0.0375. This suggests the box and cylinder may be swapped in Z, or the box is being built in the wrong orientation.
# 2. The rectangle's dimensions are swapped; the rectangle should be long in X (0.691425) and wide in Y (0.093715). It was constructed with the wrong orientation.
# 3. There are two solids instead of one. This may be due to the rectangle not being tangent to the cylinder but instead being offset.
# Solution: Properly align the box so that its -Y edge is tangent to the +Y edge of the cylinder. The box should sit atop the cylinder (Z = base_height), with its bottom face at Z = base_height and its -Y face tangent to the circle at Y = base_diameter/2. The box should be centered in X (length direction), and in Y its -Y face is at Y = base_diameter/2, so its center is at Y = base_diameter/2 + rect_width/2. The box should be extruded in Z to rect_height, which is less than base_height.
# After construction, rotate the assembly 90 deg about X so the bulb points downwards (as per request).

base_diameter = 0.15
base_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625
# Build the bulb (cylinder)
wp = cq.Workplane('XY')
result = wp.circle(base_diameter/2).extrude(base_height)
# Position the rectangle (stem) so its -Y edge is tangent to the +Y edge of the cylinder
# (centered in X, Y = base_diameter/2 + rect_width/2), at Z = base_height
stem = (
    cq.Workplane('XY')
    .workplane(offset=base_height)
    .center(0, (base_diameter/2) + (rect_width/2))
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)
# Union stem and bulb
result = result.union(stem)
# Rotate so bulb is downward (rotate 90 deg about X axis)
result = result.rotate((0,0,0), (1,0,0), 90)
result.val().exportStl("MCTS_with_Const.stl")
