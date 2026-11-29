import cadquery as cq

# Cylinder dimensions
cyl_height = 1.5
cyl_diam = 0.6
cyl_radius = cyl_diam / 2

# Cutout dimensions
cut_length = 0.235               # along X (length)
cut_width = cyl_diam             # along Y (width)
cut_height = 0.292               # along Z (height)

# Positioning: The cut starts at the top center
# So the box needs to be centered on Y, and X, and extend from Z = cyl_height - cut_height to Z = cyl_height

def make_model():
    # Create main cylinder
    cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

    # Create cut box
    cut_box = (
        cq.Workplane("XY")
        .box(cut_length, cut_width, cut_height)
        # Move the box so its bottom is at the top face of the cylinder
        .translate((0, 0, cyl_height - cut_height/2))
    )

    # Subtract cut box from cylinder
    result = cyl.cut(cut_box)
    return result

# Build and export
result = make_model()
result.val().exportStl("ToT.stl")