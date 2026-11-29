import cadquery as cq
import math

# Cylinder parameters
diameter = 0.375
radius = diameter / 2
height = 0.691189

top_chord = 0.208765  # Length of the slice along the top face

# 1. Create the main cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# 2. Define the slicing plane using a thin cutting box
# The cutting box will remove approximately 1/3 of the cylinder
def make_cutting_box():
    # The chord at the top is 0.208765 units, which is less than the full diameter
    # We'll position the cutting box such that it starts at one side of the base and cuts at an angle
    # Calculate the angle relative to the cylinder center
    top_offset = top_chord / 2
    # The box will be larger than the cylinder to ensure a clean cut
    box_length = diameter * 1.5
    box_width = diameter * 1.5
    box_height = height * 1.5

    # The box will be rotated about the Y axis to achieve the angled plane
    # Calculate the X offset at the top face for the chord
    # The base starts at -radius, the top at -top_offset
    # So the cutting plane passes through (-radius, 0, 0) and (-top_offset, 0, height)
    dx = (-top_offset) - (-radius)
    dz = height
    angle = math.degrees(math.atan2(dx, dz))  # Rotation about Y axis

    # Place the box so that it passes through the required points
    # Center the box on the cylinder, then shift to align the cutting plane
    # We'll move the box so that its lower edge is at x=-radius, z=0
    # and its upper edge is at x=-top_offset, z=height
    # To do this, we move the box half its length in X and half its height in Z
    
    # Start with the box centered, then translate
    box = (
        cq.Workplane("XY")
        .box(box_length, box_width, box_height, centered=(True, True, True))
        # Move the box so its "cutting face" is at the correct X/Z
        .translate(((-radius + -top_offset)/2, 0, (0 + height)/2))
        # Rotate about Y axis by the computed angle
        .rotate((0,0,0), (0,1,0), angle)
    )
    return box

cutting_box = make_cutting_box()

# 3. Subtract the cutting box from the cylinder to create the sliced shape
sliced_cyl = cyl.cut(cutting_box)

# 4. Rotate and adjust the final object for proper orientation if needed
# (No additional rotation specified, but you can adjust here if desired)

# 5. Export as STL
sliced_cyl.val().exportStl("CoT_RS.stl")
