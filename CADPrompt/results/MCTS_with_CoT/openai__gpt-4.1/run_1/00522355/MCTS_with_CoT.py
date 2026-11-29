import cadquery as cq
outer_diameter = 0.533654
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
height = 0.75
bottom_thickness = 0.017308  # Use wall thickness for bottom cap
small_circle_diameter = 0.090144
small_circle_depth = 0.034616
# Step 1: Hollow cylinder (ring extruded)
result = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)
# Step 2: Close the bottom face
result = (
    result.union(
        cq.Workplane('XY')
        .circle(inner_diameter / 2)
        .extrude(bottom_thickness)
    )
)
# Step 3: Cut tiny hollow circle at the center of the bottom
result = (
    result.faces('<Z').workplane(centerOption='CenterOfBoundBox')
    .circle(small_circle_diameter / 2)
    .cutBlind(-small_circle_depth)
)
result.val().exportStl("MCTS_with_CoT.stl")