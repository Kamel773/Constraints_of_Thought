import cadquery as cq

outer_diam = 0.533654
wall_thickness = 0.017308
inner_diam = outer_diam - 2 * wall_thickness
height = 0.75

bottom_hole_diam = 0.090144
bottom_hole_depth = 0.034616

# Step 1: Hollow cylinder (annular ring extruded)
result = (
    cq.Workplane("XY")
    .circle(outer_diam / 2)
    .circle(inner_diam / 2)
    .extrude(height)
)

# Step 2: Close the bottom with a circular face
result = (
    result
    .faces("<Z").workplane()
    .circle(inner_diam / 2)
    .extrude(-wall_thickness)
)

# Step 3: Cut tiny central hollow in the bottom
result = (
    result
    .faces("<Z").workplane()
    .hole(bottom_hole_diam, bottom_hole_depth)
)

result.val().exportStl("MCTS_with_CoT.stl")