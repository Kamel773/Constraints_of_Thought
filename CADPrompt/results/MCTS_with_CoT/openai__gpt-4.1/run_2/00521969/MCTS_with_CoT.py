import cadquery as cq
length = 0.74999
width = 0.73843
height = 0.11078
corner_radius = 0.038
# Create a rectangle with rounded corners using .rect(..., forConstruction=False).extrude()
result = (
    cq.Workplane("XY")
    .rect(length - 2 * corner_radius, width - 2 * corner_radius)
    .vertices()
    .fillet(corner_radius)
    .extrude(height)
)
result.val().exportStl("MCTS_with_CoT.stl")