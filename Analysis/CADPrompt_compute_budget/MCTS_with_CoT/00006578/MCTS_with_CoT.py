import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_diameter = 0.095635
inset_length = 0.263507
inset_width = 0.219429

# Create base prism
result = cq.Workplane("XY").box(length, width, height)

# Calculate z position of top face
z_top = height / 2

# Mark hole positions (relative to center)
hole_centers = [
    (-(length/2 - inset_length), -(width/2 - inset_width)), # bottom left
    ( (length/2 - inset_length), -(width/2 - inset_width)), # bottom right
    ( (length/2 - inset_length),  (width/2 - inset_width)), # top right
    (-(length/2 - inset_length),  (width/2 - inset_width)), # top left
]

# Drill holes from top face
result = result.faces("+Z").workplane(centerOption="CenterOfMass").pushPoints(hole_centers).hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")