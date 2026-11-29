import cadquery as cq
# Dimensions
base_length = 0.345
base_width = 0.0024
base_thickness = 0.001  # Marginal extrusion (arbitrarily small, not specified)
rod_width = 0.00375
rod_depth = 0.0075
rod_height = 0.75  # 3x base_length
# Create base rectangle
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)
# Place rod at one corner (let's use the min X/min Y corner)
rod_pos_x = -base_length/2 + rod_width/2
rod_pos_y = -base_width/2 + rod_depth/2
rod_pos_z = base_thickness  # On top of base
result = result.union(
    cq.Workplane('XY')
      .transformed(offset=(rod_pos_x, rod_pos_y, rod_pos_z))
      .box(rod_width, rod_depth, rod_height)
)
result.val().exportStl("MCTS_with_Const.stl")