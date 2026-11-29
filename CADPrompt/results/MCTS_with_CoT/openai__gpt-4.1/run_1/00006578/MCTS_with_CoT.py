import cadquery as cq
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_x = 0.263507
inset_y = 0.219429
# Create the base rectangular prism
result = cq.Workplane("XY").box(length, width, height)
# Calculate hole centers (relative to box center)
hole_centers = [
    (-(length/2 - inset_x), -(width/2 - inset_y)),  # Bottom-left
    (length/2 - inset_x, -(width/2 - inset_y)),     # Bottom-right
    (length/2 - inset_x, width/2 - inset_y),        # Top-right
    (-(length/2 - inset_x), width/2 - inset_y)      # Top-left
]
# Drill the holes from the top face
result = result.faces(">Z").workplane().pushPoints(hole_centers).hole(hole_dia)
result.val().exportStl("MCTS_with_CoT.stl")