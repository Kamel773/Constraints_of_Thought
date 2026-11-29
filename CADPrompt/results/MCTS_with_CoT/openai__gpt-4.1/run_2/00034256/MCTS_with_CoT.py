import cadquery as cq

base_length = 0.75
u_width = 0.3
wall_thickness = 0.1
closure_extra_width = 0.45
base_thickness = 0.15
clamp_height = 0.45

half_base = base_length / 2
half_width = u_width / 2
outer_width = u_width + closure_extra_width
half_outer_width = outer_width / 2

wp = cq.Workplane("XY")

left_arm_2d = (
    cq.Workplane("XY")
    .rect(wall_thickness, clamp_height)
    .translate(( -half_base + wall_thickness/2, half_width - wall_thickness/2))
)
right_arm_2d = (
    cq.Workplane("XY")
    .rect(wall_thickness, clamp_height)
    .translate(( half_base - wall_thickness/2, half_width - wall_thickness/2))
)
base_2d = (
    cq.Workplane("XY")
    .rect(base_length, wall_thickness)
    .translate((0, -half_width + wall_thickness/2))
)
closure_height = wall_thickness
closure_y = half_width + closure_height/2
closure_2d = (
    cq.Workplane("XY")
    .rect(base_length, closure_height)
    .translate((0, closure_y))
)

# Combine all 2D wires into one compound using each() then use .close().consolidateWires() to create a face
wires = [s.val() for s in [left_arm_2d, right_arm_2d, base_2d, closure_2d]]
u_shape_wire = cq.Workplane("XY").add(wires[0]).add(wires[1]).add(wires[2]).add(wires[3]).combine() # combine wires into a face

bracket_2d = u_shape_wire

bracket_3d = bracket_2d.extrude(base_thickness)

left_arm_3d = (
    cq.Workplane("XY")
    .rect(wall_thickness, clamp_height - base_thickness)
    .translate(( -half_base + wall_thickness/2, half_width - wall_thickness/2))
    .extrude(clamp_height - base_thickness)
    .translate((0, 0, base_thickness))
)
right_arm_3d = (
    cq.Workplane("XY")
    .rect(wall_thickness, clamp_height - base_thickness)
    .translate(( half_base - wall_thickness/2, half_width - wall_thickness/2))
    .extrude(clamp_height - base_thickness)
    .translate((0, 0, base_thickness))
)

result = bracket_3d.union(left_arm_3d).union(right_arm_3d)

result.val().exportStl("MCTS_with_CoT.stl")