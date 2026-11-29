import cadquery as cq

# Define main parameters in meters
outer_side = 0.06
padding = 0.0045
inner_side = outer_side - 2 * padding
height = 0.75

# Step 1: Create outer square
pipe = (
    cq.Workplane("XY")
    .rect(outer_side, outer_side)
    # Step 2: Create concentric inner square (hollow region)
    .rect(inner_side, inner_side)
    .extrude(height)
)

# Step 4: Optional fillet (commented out; enable if smooth edges are desired)
# fillet_radius = 0.003
# pipe = pipe.edges('|Z and >X or >Y').fillet(fillet_radius)

# Export the solid
pipe.val().exportStl("MCTS_with_CoT.stl")