import cadquery as cq
# Base rectangle parameters
length = 0.345
width = 0.0024
base_thickness = 0.001  # Marginal extrusion for a thin solid
# Rod parameters
rod_x = 0.00375
rod_y = 0.0075
rod_z = 0.75  # Height of the rod (3x length)
# Create the base rectangle
result = cq.Workplane('XY').box(length, width, base_thickness)
# Position for the rod: attach at one corner (let's use the lower-left, at (-(length/2), -(width/2)))
rod_center_x = -length/2 + rod_x/2
rod_center_y = -width/2 + rod_y/2
rod_center_z = base_thickness/2 + rod_z/2
# Add the rod
result = result.union(
    cq.Workplane('XY')
    .transformed(offset=(rod_center_x, rod_center_y, rod_center_z))
    .box(rod_x, rod_y, rod_z)
)
result.val().exportStl("MCTS_with_Const.stl")