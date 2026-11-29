import cadquery as cq

# Parameters
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463
fillet_radius = 0.0  # Set to a positive value if fillets are desired

# Step 1: Sketch two concentric circles on the XY plane
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    # Step 2: Extrude the ring profile
    .extrude(height)
)

# Step 3: Optional fillet on top and bottom edges
if fillet_radius > 0.0:
    # Select top and bottom outer edges for fillet
    result = result.edges('|Z').fillet(fillet_radius)

# Export the solid as STL
result.val().exportStl("MCTS.stl")