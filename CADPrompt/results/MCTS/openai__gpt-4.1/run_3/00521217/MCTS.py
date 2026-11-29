import cadquery as cq

# Dimensions
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2  # 0.029823
small_height = large_height * 5     # 3.75018

# Step 1: Sketch large circle
result = (
    cq.Workplane("XY")
    .circle(large_diameter / 2)
    .extrude(large_height)
)

# Step 2 & 3: Sketch and extrude small cylinder from bottom face of the large cylinder
result = (
    result
    .faces("<Z")  # Select bottom face
    .workplane()
    .circle(small_diameter / 2)
    .extrude(-small_height)  # Extrude downwards
)

# Export to STL
result.val().exportStl("MCTS.stl")