import cadquery as cq

# Parameters
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
radius = diameter / 2

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Position of the circle: top-right corner (on the XY plane)
# Since cadquery centers shapes at (0,0), the top-right corner is at (length/2, width/2)
cut_center_x = length / 2
cut_center_y = width / 2

# Make a cylinder (the cutout) and cut it from the block
result = (
    result
    .faces(">Z").workplane(centerOption="CenterOfMass")
    .center(cut_center_x - length/2, cut_center_y - width/2)
    .hole(diameter, height)
)

# Export as STL
result.val().exportStl("MCTS.stl")