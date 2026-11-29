import cadquery as cq

# Parameters
base_length = 0.75  # X direction, length of the U arms/base
base_width = 0.3    # Y direction, inside width between arms of the U
arm_thickness = 0.075  # Thickness of each arm (so overall outer width = base_width + 2*arm_thickness)
base_thickness = 0.15  # Thickness (height) of the base slab
closed_rect_extra = 0.45  # The amount by which the closing rectangle is wider than the U
bracket_total_height = 0.45  # Total height of bracket arms & closed rectangle

# Outer U width (across arms, not including closing rectangle)
u_outer_width = base_width + 2 * arm_thickness
# U arms extend from y=0 to y=base_length, base at y=0
# Closing rectangle at the open end (top of arms): goes from y=base_length to y=base_length+arm_thickness
# and width is (u_outer_width + closed_rect_extra)
closing_rect_width = u_outer_width + closed_rect_extra

# Start by building the base as a rectangular block
def build_bracket():
    wp = cq.Workplane("XY")
    # Make the base slab
    base = wp.rect(u_outer_width, arm_thickness).extrude(base_thickness)
    # Make left and right arms as vertical blocks
    arm_height = bracket_total_height - base_thickness
    left_arm_x = - (base_width/2 + arm_thickness/2)
    right_arm_x = (base_width/2 + arm_thickness/2)
    arms = (
        cq.Workplane("XY")
        .pushPoints([(left_arm_x, base_length/2), (right_arm_x, base_length/2)])
        .rect(arm_thickness, base_length)
        .extrude(arm_height)
        .translate((0, 0, base_thickness))
    )
    # Make the closing rectangle at the top
    closing_rect_y = base_length + (arm_thickness/2)
    closing_rect = (
        cq.Workplane("XY")
        .center(0, closing_rect_y)
        .rect(closing_rect_width, arm_thickness)
        .extrude(bracket_total_height)
    )
    # Union all parts
    bracket = base.union(arms).union(closing_rect)
    return bracket

result = build_bracket()
result.val().exportStl("MCTS_with_Const.stl")
