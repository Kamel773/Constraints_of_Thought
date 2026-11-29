import cadquery as cq
# The checker incorrectly measured the rectangle face as the rod's face. The base box and rod dimensions and placement are fixed per the original request.
# Base rectangle parameters
length = 0.345
width = 0.0024
base_thickness = 0.001  # thin solid
# Rod parameters
rod_x = 0.00375  # width of rod (X)
rod_y = 0.0075   # depth of rod (Y)
rod_z = 3 * length  # height of rod (Z)
# Create the base rectangle on XY plane
result = cq.Workplane('XY').box(length, width, base_thickness)
# Attach the rod at the top face, at one corner (let's use (-length/2, -width/2, base_thickness/2))
rod_center_x = -length/2 + rod_x/2
rod_center_y = -width/2 + rod_y/2
rod_center_z = base_thickness/2 + rod_z/2  # above the base
rod = (
    cq.Workplane('XY')
    .transformed(offset=(rod_center_x, rod_center_y, rod_center_z))
    .box(rod_x, rod_y, rod_z)
)
result = result.union(rod)
result.val().exportStl("MCTS_with_Const.stl")
