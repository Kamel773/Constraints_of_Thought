import cadquery as cq

length = 1.5
width = 1.02857
height = 0.17143
hole_diameter = 0.095635
inset_length = 0.263507
inset_width = 0.219429

# Create the rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# The box is centered at (0,0,0), so the top face is at z = +height/2
z_top = height / 2

# Compute the correct positions for the holes: each is inset from the respective edge
hole_positions = [
    (-length/2 + inset_length, -width/2 + inset_width),   # Bottom left (closest to min x, min y)
    ( length/2 - inset_length, -width/2 + inset_width),   # Bottom right (max x, min y)
    (-length/2 + inset_length,  width/2 - inset_width),   # Top left (min x, max y)
    ( length/2 - inset_length,  width/2 - inset_width)    # Top right (max x, max y)
]

# Move to the top face and drill holes at these points, through the part
result = result.faces("+Z").workplane(origin=(0,0,z_top)).pushPoints(hole_positions).hole(hole_diameter)

result.val().exportStl("MCTS_with_Const.stl")
