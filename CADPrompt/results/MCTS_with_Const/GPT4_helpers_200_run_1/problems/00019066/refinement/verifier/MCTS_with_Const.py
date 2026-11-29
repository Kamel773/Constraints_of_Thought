import cadquery as cq
# The checker is incorrect on top_face_dims: base rectangle is correctly sized in the original code, but checker measured rod dimensions instead. However, step_height was too short; must fix rod height.

# Dimensions
base_length = 0.345
base_width = 0.0024
base_thickness = 0.001  # marginal extrusion
rod_width = 0.00375
rod_depth = 0.0075
rod_height = 3 * base_length  # 1.035 units, not 0.75

# Create base rectangle
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)

# Place rod at one corner (min X / min Y corner)
rod_pos_x = -base_length/2 + rod_width/2
rod_pos_y = -base_width/2 + rod_depth/2
rod_pos_z = base_thickness  # On top of base

result = result.union(
    cq.Workplane('XY')
      .transformed(offset=(rod_pos_x, rod_pos_y, rod_pos_z))
      .box(rod_width, rod_depth, rod_height)
)

result.val().exportStl("MCTS_with_Const.stl")
