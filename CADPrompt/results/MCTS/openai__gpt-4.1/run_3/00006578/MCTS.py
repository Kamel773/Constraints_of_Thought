import cadquery as cq

# Dimensions
length = 1.5
width = 1.02857
height = 0.17143
hole_dia = 0.095635
inset_x = 0.263507  # inset from length edge (x direction)
inset_y = 0.219429  # inset from width edge (y direction)

# Create the base rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole positions relative to center
x_positions = [
    -length/2 + inset_x,  # left
    length/2 - inset_x    # right
]
y_positions = [
    -width/2 + inset_y,   # front
    width/2 - inset_y     # back
]

# Create four holes at the corners (on the top face)
for x in x_positions:
    for y in y_positions:
        result = (
            result.faces('>Z')
            .workplane(centerOption="CenterOfMass")  # Note: capitalization corrected
            .pushPoints([(x, y)])
            .hole(hole_dia)
        )

# Export as STL
result.val().exportStl("MCTS.stl")