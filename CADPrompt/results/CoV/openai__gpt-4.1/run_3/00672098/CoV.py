import cadquery as cq

length = 0.337772
width = 0.75
height = 0.021792
margin = 0.01816
extra_thickness = 0.005

# Main base
base = cq.Workplane('XY').box(length, width, height)

# Cutout (for U-shape)
cutout_length = length - 2 * margin
cutout_height = width - margin  # Leave margin at the bottom only
cutout_center_y = (width / 2) - (margin / 2) - (cutout_height / 2)  # Shift upwards

# Create the cutout block
cutout = (
    cq.Workplane('XY')
    .center(0, cutout_center_y)
    .rect(cutout_length, cutout_height)
    .extrude(height + 0.001)  # Slightly over to guarantee cut through
)

u_shape = base.cut(cutout)

# Add extra thickness to the top face
# Must provide a 2D profile for extrude; use .workplane() and .rect() before extrude
result = (
    u_shape
    .faces('>Z')
    .workplane()
    .rect(length, width)
    .extrude(extra_thickness)
)

result.val().exportStl('CoV.stl')