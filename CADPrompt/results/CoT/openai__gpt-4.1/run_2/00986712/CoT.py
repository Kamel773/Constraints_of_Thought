import cadquery as cq

# Parameters
total_length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_padding = -0.639071

# Create the rectangle sketch and extrude to height
result = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Fillet two corners on the same long edge (left edge: x = -total_length/2)
# Vertices order: bottom-left(0), bottom-right(1), top-right(2), top-left(3)
# Fillet bottom-left and top-left: x = -total_length/2 at y = -width/2 and y = +width/2
solid = result.vertices(
    "X == {0} and (Y == {1} or Y == {2})".format(
        -total_length/2, -width/2, width/2
    )
).fillet(fillet_radius)

# Hole positions: left edge, close to each filleted corner, offset by hole_padding along length and height
hole_positions = [
    (-total_length/2 + hole_padding, -width/2, height/2),
    (-total_length/2 + hole_padding,  width/2, height/2)
]

for pos in hole_positions:
    # set workplane origin to (0,0,pos[2]) and center appropriately
    solid = solid.faces('>Z').workplane(origin=(0,0,pos[2])).center(pos[0], pos[1]).hole(hole_diameter)

# Export the result
solid.val().exportStl("CoT.stl")
