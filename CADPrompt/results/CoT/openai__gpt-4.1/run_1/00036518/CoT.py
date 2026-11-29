import cadquery as cq
import math

# Parameters
diameter = 0.375
radius = diameter / 2
height = 0.691189
slice_length = 0.208765

# Create the base cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# Define the cutting plane as a thin box that will slice off ~1/3 of the cylinder
# The box will be placed such that it starts at the base on one side,
# rises at an angle, and at the top it is offset by slice_length along the top face.

# The slicing plane is defined by 3 points:
# P0: (-radius, -radius, 0)  (on base)
# P1: (radius, -radius, 0)   (on base)
# P2: (radius, -radius + slice_length, height)  (on top, offset by slice_length)

# To cut, create a large box and rotate it to match the slicing plane

# Calculate the angle for the slicing plane
angle = math.degrees(math.atan2(slice_length, height))  # in degrees

# The cutting box must be large enough to cover the cylinder
box_length = diameter * 2
box_width = diameter * 2
box_height = height * 2

# Start with a box centered at the origin, then move and rotate it
cut_box = (
    cq.Workplane("XY")
    .box(box_length, box_width, box_height, centered=(True, True, False))
    # Move the box so its base aligns with Z=0
    .translate((0, 0, 0))
    # Rotate the box around the X axis by the required angle
    .rotate((0, 0, 0), (1, 0, 0), angle)
    # Move the box so its bottom front edge aligns with the front of the cylinder
    .translate((0, -radius, 0))
)

# Slice the cylinder using the cutting box
sliced_cyl = cyl.cut(cut_box)

# Rotate for proper orientation (optional, as needed)
# For now, keep as is. If needed, add a rotation or translation here.

# Export the result
sliced_cyl.val().exportStl("CoT.stl")
