import cadquery as cq

# Parameters
outer_dia = 0.533654
wall_thickness = 0.017308
inner_dia = outer_dia - 2 * wall_thickness  # 0.499038
height = 0.75
bottom_circle_thickness = wall_thickness
small_hole_dia = 0.090144
small_hole_depth = 0.034616

# Step 1: Hollow cylinder (ring)
result = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(height)
)

# Step 2: Close off the bottom with a solid disk
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(inner_dia / 2)
    .extrude(bottom_circle_thickness)
)

# Step 3: Cut tiny hollow circle at the bottom center
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(small_hole_dia, small_hole_depth)
)

# Export the result
result.val().exportStl("MCTS_with_CoT.stl")