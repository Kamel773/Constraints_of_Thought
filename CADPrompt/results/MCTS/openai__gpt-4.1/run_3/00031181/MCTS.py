import cadquery as cq

# Dimensions in meters
length = 0.61135
width = 0.36026
height = 0.33843

# Step 1: Sketch rectangle centered on XY plane
result = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    # Step 2: Extrude symmetrically to total height
    .extrude(height, both=True)
)

# Step 3: The prism is centered at the origin by construction

# Export to STL
result.val().exportStl("MCTS.stl")