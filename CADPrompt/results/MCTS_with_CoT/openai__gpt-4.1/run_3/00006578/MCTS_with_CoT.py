import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_length = 0.263507
inset_width = 0.219429

# Create base prism
result = cq.Workplane("XY").box(length, width, height)

# Calculate hole positions (relative to center at (0,0) on top face)
hole_centers = [
    (-(length/2 - inset_length), -(width/2 - inset_width)),
    ( (length/2 - inset_length), -(width/2 - inset_width)),
    ( (length/2 - inset_length),  (width/2 - inset_width)),
    (-(length/2 - inset_length),  (width/2 - inset_width))
]

# Drill holes through top face at calculated positions
result = (
    result
    .faces("+Z")
    .workplane()
    .pushPoints(hole_centers)
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")