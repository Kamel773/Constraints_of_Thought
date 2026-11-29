import cadquery as cq

# Parameters
length = 1.16102
width = 0.0729
height = 1.5
diameter_hole = 0.072899

# Plate base (centered at origin)
plate = cq.Workplane("XY").box(length, width, height)

# Calculate hole positions (relative to plate center)
center_x_left_hole = -0.5 * length + 0.252909
center_y_left_hole = 0.5 * width  # face at +Y (top face in XY plane)
center_z_left_hole = 0.5 * height - 0.595655

center_x_right_hole = 0.5 * length - 0.127776
center_y_right_hole = 0.5 * width  # face at +Y (top face in XY plane)
center_z_right_hole = 0.5 * height - 0.595655

# Create holes parallel to y-axis (width), thus cylinder axis is along Y
def cut_hole(solid, x, y, z):
    # Select the +Y face (single face, so guaranteed coplanar)
    return (
        solid.faces(">Y").workplane(centerOption="CenterOfMass")
        .transformed(offset=(x, 0, z), rotate=(0, 90, 0))
        .hole(diameter_hole, width + 1e-3) # slightly overcut to ensure through-all
    )

result = plate
result = cut_hole(result, center_x_left_hole, center_y_left_hole, center_z_left_hole)
result = cut_hole(result, center_x_right_hole, center_y_right_hole, center_z_right_hole)

# Export STL
result.val().exportStl("Const.stl")