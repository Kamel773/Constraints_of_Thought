import cadquery as cq

length = 1.5
width = 1.02857
height = 0.17143
hole_diameter = 0.095635
inset_length = 0.263507
inset_width = 0.219429

# Create the rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Calculate Z position for the top face
z_top = height / 2

# Compute the X and Y positions for all four holes
hole_positions = [
    (-length/2 + inset_length, -width/2 + inset_width),  # Bottom left (as viewed from top)
    ( length/2 - inset_length, -width/2 + inset_width),  # Bottom right
    (-length/2 + inset_length,  width/2 - inset_width),  # Top left
    ( length/2 - inset_length,  width/2 - inset_width)   # Top right
]

# Drill four holes through the top face at the specified positions
result = result.faces("+Z").workplane(centerOption="CenterOfMass").pushPoints(hole_positions).hole(hole_diameter)

result.val().exportStl("MCTS_with_Const.stl")