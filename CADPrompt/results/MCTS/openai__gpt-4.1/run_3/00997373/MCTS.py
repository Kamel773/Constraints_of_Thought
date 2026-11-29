import cadquery as cq

# Parameters
length = 1.5               # X axis
height = 1.22283           # Y axis
width = 0.016304           # Z axis
hole_diameter = 0.130435
hole_radius = hole_diameter / 2
hole_count = 3
hole_spacing = 0.195652
hole_x = 0.433378          # Distance from left edge (X axis)
hole_z = width / 2         # Centered through width (Z axis)

# Calculate Y positions of holes (vertical alignment)
first_hole_y = (height - (hole_spacing * (hole_count - 1))) / 2  # Center holes vertically
hole_ys = [first_hole_y + i * hole_spacing for i in range(hole_count)]

# Create the base solid
result = (
    cq.Workplane("XY")
    .rect(length, height)
    .extrude(width)
)

# Cut the holes - fix: select the top or bottom face explicitly for co-planarity
# We'll use the top face (">Z") to drill from the top through the part
for y in hole_ys:
    result = (
        result.faces("<Z")   # Select bottom face (start on Z-min, to go through thickness)
        .workplane(centerOption="CenterOfMass")
        .center(hole_x - length/2, y - height/2)
        .hole(hole_diameter)
    )

# Export as STL
result.val().exportStl("MCTS.stl")