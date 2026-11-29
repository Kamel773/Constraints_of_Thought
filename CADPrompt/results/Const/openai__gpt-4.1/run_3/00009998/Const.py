import cadquery as cq

# Parameters
length = 0.333333
width = 0.066667
height = 0.083333
cylinder_radius = width / 3  # 0.022222
cylinder_height = 0.666667

def make_model():
    # Step 1 & 2: Create the base rectangle extruded upward from z=0
    base = (
        cq.Workplane("XY")
        .rect(length, width)
        .extrude(height)
    )
    # Step 3: Cylinder dimensions
    # Step 4 & 5: Position cylinder on top of the rectangle, centered in x, close to +Y edge
    # The center of the rectangle in x is at x=0; in y, from -width/2 to +width/2
    # Place the cylinder center at:
    #   x = 0 (center along length)
    #   y = (width / 2) - cylinder_radius - epsilon, epsilon small (say 0.001)
    epsilon = 0.001  # Small gap to avoid overlap
    cyl_center_x = 0  # Centered along length
    cyl_center_y = (width / 2) - cylinder_radius - epsilon  # Very close to +Y edge
    cyl_center_z = height  # Top surface of base
    cylinder = (
        cq.Workplane("XY")
        .workplane(offset=height)
        .center(cyl_center_x, cyl_center_y)
        .circle(cylinder_radius)
        .extrude(cylinder_height)
    )
    # Combine base and cylinder
    model = base.union(cylinder)
    return model

# Create the model and export
result = make_model()
result.val().exportStl("Const.stl")