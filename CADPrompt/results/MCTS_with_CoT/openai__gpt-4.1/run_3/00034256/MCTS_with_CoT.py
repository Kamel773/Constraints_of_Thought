import cadquery as cq
# Dimensions
base_length = 0.75
u_width = 0.3
wall_thickness = 0.075  # Reasonable wall thickness (implicit from design, can be adjusted)
base_height = 0.15
arm_height = 0.3
closure_extra = 0.45
closure_length = u_width + closure_extra

# 1. Sketch U-shape
# Start at origin, left-bottom of U
wp = cq.Workplane('XY')
# Draw outer U shape (counterclockwise)
pts = [
    (0, 0),
    (base_length, 0),
    (base_length, base_height),
    (base_length, base_height + arm_height),
    (base_length - wall_thickness, base_height + arm_height),
    (base_length - wall_thickness, base_height),
    (wall_thickness, base_height),
    (wall_thickness, base_height + arm_height),
    (0, base_height + arm_height),
    (0, base_height),
    (0, 0)
]
# But the U arms are at the ends, base connects them, and closure will be added later
# Instead, create a rectangle for the base, then cut out the U slot
outer = wp.rect(base_length, base_height).extrude(base_height)
# We want to create the full base, then add arms
# Let's refine approach: draw base, then arms, then closure
# 2. Base
result = cq.Workplane('XY').rect(base_length, u_width).extrude(base_height)
# 3. Arms: two rectangles at each end
arm_length = (base_length - u_width) / 2
# Left arm
left_arm = (
    cq.Workplane('XY')
    .workplane(offset=base_height)
    .transformed(offset=(-(base_length/2 - arm_length/2), 0, 0))
    .rect(arm_length, wall_thickness)
    .extrude(arm_height)
)
# Right arm
right_arm = (
    cq.Workplane('XY')
    .workplane(offset=base_height)
    .transformed(offset=((base_length/2 - arm_length/2), 0, 0))
    .rect(arm_length, wall_thickness)
    .extrude(arm_height)
)
# Reposition arms to match U-shape
left_arm = left_arm.translate((-(base_length/2 - arm_length/2), 0, 0))
right_arm = right_arm.translate(((base_length/2 - arm_length/2), 0, 0))
result = result.union(left_arm).union(right_arm)
# 4. Closure: rectangle wider than U by 0.45 units on open side
closure_x = 0  # Centered in X
closure_y = (u_width / 2) + (closure_extra / 2)
closure = (
    cq.Workplane('XY')
    .workplane(offset=base_height + arm_height)
    .center(0, closure_y)
    .rect(base_length + closure_extra, wall_thickness)
    .extrude(base_height)
)
result = result.union(closure)
result.val().exportStl("MCTS_with_CoT.stl")