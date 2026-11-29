import cadquery as cq

# All units in inches
def make_plate():
    plate_size = 1.3125
    plate_thickness = 0.0625
    hole_dia = 0.05
    corner_offset = 0.125  # Distance from each edge to hole center
    
    # Base plate
    plate = (
        cq.Workplane("XY")
        .rect(plate_size, plate_size)
        .extrude(plate_thickness)
    )
    
    # Positions for holes (near corners)
    half = plate_size / 2
    positions = [
        ( half - corner_offset,  half - corner_offset),
        ( half - corner_offset, -half + corner_offset),
        (-half + corner_offset,  half - corner_offset),
        (-half + corner_offset, -half + corner_offset)
    ]
    
    # Drill holes
    plate = (
        plate.faces("<Z")
        .workplane(centerOption="CenterOfBoundBox")
        .pushPoints(positions)
        .hole(hole_dia)
    )
    return plate

def make_hollow_cylinder():
    outer_dia = 1.0
    inner_dia = 0.9375
    height = 0.6875
    # Make the cylinder centered at origin
    cyl = (
        cq.Workplane("XY")
        .circle(outer_dia/2)
        .circle(inner_dia/2)
        .extrude(height)
    )
    return cyl

# Create base plate with holes
plate = make_plate()

# Create hollow cylinder
cylinder = make_hollow_cylinder()

# The plate is at Z=0 to Z=0.0625, center of plate at Z=0.03125
# The cylinder should be centered in XY, and extend through the plate, so its base should be at Z=0
# Union the two
assembly = plate.union(cylinder)

# Translate the whole assembly upward by 0.03125 inches in Z
final_part = assembly.translate((0, 0, 0.03125))

# Export
final_part.val().exportStl("MCTS.stl")